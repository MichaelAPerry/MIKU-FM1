#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Execute the real DANCE, BANK, PHRASE and LIBRARY page functions and check every text rectangle.
Pinned Dinghy FONT_S advances 8px/height16; FONT_L advances16px/height32.
These are host layout checks, not emulator or hardware screenshots.
"""
import pathlib, subprocess, sys, tempfile
root=pathlib.Path(sys.argv[1]);cc=sys.argv[2]
native=(root/'native/dinghy.c').read_text()
def block(start,end):
 a=native.index(start)
 return native[a:native.index(end,a)]
code=r'''
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "firmware/song/song.h"
#include "firmware/song/phrase.h"
#include "firmware/song/mora.h"
#include "firmware/audio/fvoice/fvoice_tables.h"
#include "firmware/song/dx7_edit.h"
#include "firmware/audio/dx7/bank.h"
typedef struct {int w,h;} Font;
static const Font FONT_S={8,16},FONT_L={16,32};
#define UI_BLUE 1
#define C_TEL UI_BLUE
#define UI_PINK 2
#define C_PNK UI_PINK
#define C_WHITE 3
#define LOOK_MUTED 4
#define NSLOT 10
#define SF_COUNT 4
#define UB_N 32
#define DXS_VOICE 128
static Song sg;static struct{unsigned slot,pan[4];}pf;
static unsigned trk,dx_page,dx_src,ub_cursor,dx_cursor,dx_op,modified,library_cursor,playing,fm1_ms,st_slot,pending;
static uint8_t ub[4096];static const char *pnm[4][1]={{"VOICE"},{"MARIMBA"},{"HARD ACID"},{"808"}};
static unsigned ub_ok=1,save_ok=1;static uint8_t saved[128];
static void toast(const char*s,int e){(void)s;(void)e;}
static int ub_put(unsigned n,const uint8_t*p){(void)n;memcpy(saved,p,128);return save_ok;}
static int wr(int x,int n){return (x%n+n)%n;}
static unsigned en_pre(unsigned t,unsigned p){(void)t;(void)p;return 0;}
unsigned db_active(const Song*g,unsigned t){(void)g;(void)t;return 1;}
unsigned db_value(const Song*g,unsigned t,unsigned op,unsigned page,unsigned k){(void)g;(void)t;(void)op;(void)page;(void)k;return 99;}
unsigned db_limit(unsigned p,unsigned k){(void)p;(void)k;return 99;}
static int st_pending(unsigned t){(void)t;return pending;}
static int empty_slot=-1;
static int slot_name(unsigned n,char *s){if((int)n==empty_slot)return 0;strcpy(s,"WWWWWWWW");return 1;}
static const char *sf_title(unsigned n){(void)n;return "WWWWWWWWWWWWWWWWWWWW";}
static void cat(char*d,const char*s){strcat(d,s);}
static void catn(char*d,unsigned n){sprintf(d+strlen(d),"%u",n);}
static void ui_back(unsigned b){(void)b;}static void ui_header(void){}static void ui_badge(void){}
static void ui_panel(int x,int y,int w,int h,int s){(void)x;(void)y;(void)w;(void)h;(void)s;}
static void cv_rect(int x,int y,int w,int h,int c){
 (void)x;(void)h;(void)c;
 if(w==26 && y<180){fprintf(stderr,"operator bar over caption\n");exit(7);}
}
static struct{int x,y,w,h;char s[80];}box[100];static unsigned count,failures;
static void txt(int x,int y,const Font*f,const char*s,int c,int al){
 (void)c;int w=(int)strlen(s)*f->w;x-=al==1?w/2:al==2?w:0;if(!w)return;
 if(x<1||y<0||x+w>239||y+f->h>240){fprintf(stderr,"bounds: %s (%d,%d,%d,%d)\n",s,x,y,w,f->h);failures++;}
 for(unsigned i=0;i<count;i++)if(x<box[i].x+box[i].w&&x+w>box[i].x&&y<box[i].y+box[i].h&&y+f->h>box[i].y){fprintf(stderr,"overlap: %s / %s\n",s,box[i].s);failures++;}
 box[count].x=x;box[count].y=y;box[count].w=w;box[count].h=f->h;strcpy(box[count++].s,s);
}
#include "native/bank_ui.inc"
#include "native/library_ui.inc"
#define RGB(r,g,b) 0
#define BG 0
#define text_w(f,s) ((int)strlen(s)*(f)->w)
#define cv_text(x,y,f,s,c) txt(x,y,f,s,c,0)
#define cv_begin(w,h,c)
#define cv_blit(x,y)
#define ui_rim(y,h)
static unsigned toast_until,toast_err;static const char *toast_s;
static struct{unsigned act,mora;}en;
static const char *vstr(unsigned m){(void)m;return m?"ThroUgh":"AbCde";}
static unsigned shown_row(void){return 63;}
static void num(char *s,unsigned n){sprintf(s,"%u",n);}
''' + ''.join([
 block('static const char *const sname[','static const char *const cqn['),
 block('static const char *const dnn[','static const char *const pnm['),
 block('static void pg_dance(', '#include "lyrics_ui.inc"'),
 r"""
static Phrase ph_cur;
static unsigned ph_idx=63,ph_pos,ph_ecur,ph_editing,ph_ok,ph_elang,crow=63;
static char ph_etext[PH_TEXT];
const char *mora_str(unsigned m){(void)m;return "shi";}
static void head(const char *name,const char *l2,int c){
 txt(30,0,&FONT_L,name,c,0);txt(4,32,&FONT_S,l2,c,0);
}
""",
 'static void ph_line(' + (root/'native/phrase_ui.inc').read_text().split(
     'static void ph_line(',1)[1].split('/* ---- USB:',1)[0],
 'static unsigned ed_mora;\n',
 block('static int32_t dial_q=', 'static void ring('),
]) + r'''
int main(void){unsigned cases=0;
 ed_mora=SG_SYL0;dial_q=ed_mora*256;count=0;dial();cases++;
 if(count!=3||strcmp(box[1].s,"THROUGH")||
    box[0].x+box[0].w>box[1].x-5||box[2].x<box[1].x+box[1].w+5)return 12;
 char line[64]="old";ph_line(line,"short",28,28);if(*line)return 4;
 for(unsigned k=0;k<6;k++){cat(line,dnn[k]);cat(line,"! ");}
 if(strlen(line)>29)return 5;
 sg.bpm=240;en.act=1;
 for(playing=0;playing<2;playing++)for(unsigned section=0;section<SEC_N;section++){
  count=0;sg.nrows=64;sg.row[63].sect=section;pg_dance();cases++;
  if(playing&&strcmp(box[1].s,"ABCDE"))return 6;
  if(playing){
   en.mora=SG_SYL0;count=0;pg_dance();cases++;
   if(strcmp(box[1].s,"THROUGH"))return 11;
   en.mora=0;
  }
 }
 memset(ph_cur.name,'W',12);memset(ph_etext,'W',PH_TEXT-1);
 ph_cur.bpm=240;ph_cur.n=PH_SYL;ph_pos=PH_SYL-1;
 for(unsigned i=0;i<PH_SYL;i++)strcpy(ph_cur.s[i].spell,"WWWWW");
 for(playing=0;playing<2;playing++)for(ph_ok=0;ph_ok<2;ph_ok++)for(ph_editing=0;ph_editing<2;ph_editing++)
 for(ph_elang=0;ph_elang<2;ph_elang++)for(ph_ecur=0;ph_ecur<PH_TEXT;ph_ecur++){
  count=0;ph_cur.lang=1-ph_elang;
  for(unsigned b=0;b<5;b++)pg_phrase(b);
  if(ph_editing&&strcmp(box[1].s,ph_elang?"64 JP":"64 EN"))return 8;
  if(!ph_editing&&!strstr(box[1].s," R64"))return 9;
  cases++;
 }
 memset(sg.name,'W',8);memset(ub+118,'W',10);memset(sg.dx7[0]+118,'W',10);memset(sg.dx7[1]+118,'W',10);modified=1;st_slot=31;
 for(trk=1;trk<=2;trk++)for(dx_src=0;dx_src<2;dx_src++)for(dx_page=0;dx_page<DB_PAGES;dx_page++)for(dx_op=0;dx_op<6;dx_op++)for(pending=0;pending<2;pending++){
  count=0;pg_bank(0);pg_bank(1);cases++;
 }
 for(unsigned i=0;i<6;i++)ub[17*i+14]=99;dx_src=1;dx_page=0;trk=1;count=0;pg_bank(1);cases++;
 count=0;dx_src=1;playing=0;bank_name_begin();pg_bank(0);pg_bank(1);cases++;
 bank_name[0]='Z';save_ok=0;bank_name_save();if(!bank_naming)return 2;
 save_ok=1;bank_name_save();if(bank_naming||saved[118]!='Z'||memcmp(saved,ub,118))return 3;
 for(playing=0;playing<2;playing++)for(library_cursor=0;library_cursor<10;library_cursor++)for(pf.slot=0;pf.slot<10;pf.slot++){
 count=0;for(unsigned b=0;b<5;b++)pg_library(b);cases++;
 }
 empty_slot=9;pf.slot=0;library_cursor=9;count=0;pg_library(2);cases++;
 if(strcmp(box[1].s,"EMPTY")||strcmp(box[2].s,"EDIT NEW"))return 10;
 printf("%u page states, %u text layout failures\n",cases,failures);return failures?1:0;
}
'''
with tempfile.TemporaryDirectory() as tmp:
 p=pathlib.Path(tmp);(p/'layout.c').write_text(code)
 subprocess.run([cc,'-std=c11','-O2','-I'+str(root),str(p/'layout.c'),'-o',str(p/'layout')],check=True)
 subprocess.run([str(p/'layout')],check=True)
