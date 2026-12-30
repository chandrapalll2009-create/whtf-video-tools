#!/usr/bin/env python3
"""Word-by-word caption timing with speaker colours.
Example: caption_highlight.py "STOP THEM" --speaker police --start 12.0 --word-seconds 0.35
"""
import argparse, json
COLOURS = {"robber":"#3B82F6","police":"#FACC15","driver":"#F97316","narrator":"#FFFFFF"}
def main():
    p=argparse.ArgumentParser(); p.add_argument("text")
    p.add_argument("--speaker",default="narrator",choices=COLOURS)
    p.add_argument("--start",type=float,default=0.0)
    p.add_argument("--word-seconds",type=float,default=0.35)
    a=p.parse_args()
    words=a.text.split()
    out=[{"word":w,"start":round(a.start+i*a.word_seconds,3),
          "end":round(a.start+(i+1)*a.word_seconds,3),
          "highlight":COLOURS[a.speaker]} for i,w in enumerate(words)]
    print(json.dumps(out,indent=2))
if __name__=="__main__": main()
