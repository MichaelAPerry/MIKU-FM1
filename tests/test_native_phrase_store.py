# SPDX-License-Identifier: GPL-3.0-only
"""Run the device's real phrase page code (native/phrase_ui.inc) against a stub platform whose poll behaves like
Dinghy's: the SysEx frame in hand stays ready until app_sysex returns, and polling meanwhile offers it again."""
from pathlib import Path
import subprocess,sys,tempfile
root=Path(sys.argv[1]);build=Path(sys.argv[2])
code=r'''
#include "firmware/app/engine.h"
#include "firmware/song/mkx.h"
#include "firmware/song/phrase.h"
#include "firmware/song/mora.h"
#include <assert.h>
#include <stdio.h>
#include <string.h>
#define PHRASES_AT 0x10000u
enum {PG_PHRASE,BTN_X};enum {C_TEL,C_WHITE,C_PNK};
#define RGB(r,g,b) 0
#define FELUCCA_ID "test"
static int FONT_S,FONT_L;
static Song sg;static Undo un;static Engine real;
static struct {int act;} en;
static uint8_t enc[SONG_ENC_CAP],flash[PH_N*PH_REC];
static uint32_t fm1_ms,playing,page,crow,ed_mora,modified,u_kind,oct,toast_until,erases,depth,deepest,replies,tail;
static const uint8_t *frame;static uint32_t frame_n;static char drawn[8][64];static int ndrawn;
static void mkx_app(const uint8_t *p,uint32_t n);
static void platform_poll(void){                /* ota_service(): offer the frame, release it afterwards */
    fm1_ms++;if(tail&&!--tail)en.act=0;
    if(frame){if(++depth>deepest)deepest=depth;assert(depth<200);mkx_app(frame,frame_n);frame=0;depth--;}
}
#define en_post(e,k,a,b,c) ((void)0)
static uint32_t silence(void){uint32_t t=fm1_ms;while(en.act&&fm1_ms-t<800u)platform_poll();return !en.act;}
#define en_set_live(e,i,f) ((void)(f))
static void mk(uint32_t m){(void)m;}
static void lk(void){}static void ulk(void){}static void stop_wait(void){}static void after_load(void){}
static void toast(const char *s,uint32_t e){(void)s;(void)e;}
static void cat(char *d,const char *s){while(*d)d++;while((*d++=*s++)!=0);}
static void catn(char *d,uint32_t n){char t[12];snprintf(t,sizeof t,"%u",n);cat(d,t);}
static int32_t cl(int32_t v,int32_t lo,int32_t hi){return v<lo?lo:v>hi?hi:v;}
static int32_t wr(int32_t v,int32_t n){v%=n;return v<0?v+n:v;}
static void head(const char *a,const char *b,int c){(void)a;(void)b;(void)c;}
static void ui_panel(int a,int b,int c,int d,int e){(void)a;(void)b;(void)c;(void)d;(void)e;}
static void txt(int x,int y,const void *f,const char *s,int c,int m){(void)x;(void)y;(void)f;(void)c;(void)m;snprintf(drawn[ndrawn++&7],64,"%s",s);}
static int st_read(uint32_t at,void *p,uint32_t n){memcpy(p,flash+at-PHRASES_AT,n);return 0;}
static int fl_erase4k(uint32_t at,uint32_t *t){(void)t;assert(!en.act);erases++;memset(flash+at-PHRASES_AT,255,4096);return 0;}
static int fl_write(uint32_t at,const void *p,uint32_t n){memcpy(flash+at-PHRASES_AT,p,n);return 0;}
static void ota_wire_send(const uint8_t *p,uint32_t n){(void)p;(void)n;replies++;}
#include "native/phrase_ui.inc"
static void make(Phrase *p,const char *text){int at;memset(p,0,sizeof *p);p->bpm=120;p->deflen=2;memcpy(p->name,"TEST        ",12);assert(!ph_compile(text,PH_EN,p,&at));}
int main(void){
    static uint8_t wire[MKX_FRAME_CAP],scratch[MKX_RAW_CAP],rec[PH_REC];Phrase a,b;MkxMessage m={0};int n;
    (void)real;make(&a,"one two three");make(&b,"sing a song");
    /* a phrase arriving while a note still rings: handled once, stored once, answered once */
    assert(!ph_encode(&a,rec));m.cmd=MKX_PHRASE_PUT;m.arg=5;m.data=rec;m.len=PH_REC;
    n=mkx_message_build(&m,scratch,wire,sizeof wire);assert(n>0);
    en.act=1;tail=20;frame=wire+1;frame_n=(uint32_t)n-2u;platform_poll();
    printf("depth %u erases %u replies %u\n",deepest,erases,replies);
    assert(erases==1&&replies==1);assert(!memcmp(flash+5*PH_REC,rec,PH_REC));
    /* a phrase arriving while the device stores its own must not replace it or its sector */
    ph_new=b;en.act=1;tail=20;m.arg=40;n=mkx_message_build(&m,scratch,wire,sizeof wire);frame=wire+1;frame_n=(uint32_t)n-2u;
    assert(!ph_store(6,&ph_new));assert(!ph_encode(&b,rec));assert(!memcmp(flash+6*PH_REC,rec,PH_REC));
    assert(!ph_encode(&a,rec)&&!memcmp(flash+5*PH_REC,rec,PH_REC));
    /* a voice that never falls silent: refuse, never erase */
    erases=0;en.act=1;tail=0;assert(ph_store(6,&b)&&!erases);en.act=0;
    /* the typing screen after a long text then a short one: nothing of the long one is left */
    ph_editing=1;memset(ph_etext,'X',PH_TEXT-1);ph_etext[PH_TEXT-1]=0;ph_ecur=PH_TEXT-1;for(uint32_t i=1;i<4;i++)pg_phrase(i);
    memset(ph_etext,0,PH_TEXT);strcpy(ph_etext,"HI");ph_ecur=2;ndrawn=0;for(uint32_t i=1;i<4;i++)pg_phrase(i);
    assert(!strcmp(drawn[0],"HI|"));for(int i=1;i<6;i++)assert(!drawn[i][0]);
    return 0;
}
'''
with tempfile.TemporaryDirectory() as tmp:
    c=Path(tmp)/'t.c';c.write_text(code)
    src=[root/'firmware/song'/f for f in ('phrase.c','mkx.c','song.c','song_io.c','mora.c','lyrics.c','english.c')]+[root/'firmware/audio/dx7/dx7.c']
    subprocess.run([sys.argv[3],'-std=gnu11','-w','-fsanitize=address,undefined','-fno-sanitize-recover=all','-ffunction-sections','-Wl,--gc-sections','-I',str(root),str(c),*map(str,src),'-o',str(Path(tmp)/'t'),
        *[str(p) for p in build.rglob('libfmband.a')],*[str(p) for p in build.rglob('libmiku_song.a')],*[str(p) for p in build.rglob('libmiku_dx7.a')],*[str(p) for p in build.rglob('libfmband.a')],*[str(p) for p in build.rglob('libmiku_core.a')],'-lm'],check=True)
    subprocess.run([str(Path(tmp)/'t')],check=True)
