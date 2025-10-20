# -*- coding: utf-8 -*-
"""
Created on Sun Oct 19 21:42:57 2025

@author: joeyj
"""

dialog=input('enter txt:')
dialog_1=open(dialog)
name=[]
line_no=dict()
wordy=dict()

#first, deal with speaker and number of lines:
for a in dialog_1:
    a.rstrip()
    b=a.split()
    talker=b[0]
    name.append(talker)
    
#verification step: to check if there is a list of names
#print(name)

for n in name:
    line_no[n]=line_no.get(n,0)+1
    
fd=list(line_no.keys())


fd = list(line_no.keys())

# Read file again for word counting
# realines splits lines into elements in a list.Each element in the list is a sentence.
dialog_2 = open(dialog).readlines()

for m in fd:
    for c in dialog_2:
        c = c.rstrip()
        if c.startswith(m):
            d = c.split()
            #print(d[1:])
            d1 = len(d[1:])
            wordy[m] = wordy.get(m, 0) + d1  
        else:
            continue

#determining the most talkative person based on the number of words spoke:
talkmost=[]
for aa,bb in wordy.items():
    talkmost.append((bb,aa))
(fg,fh)=max(talkmost)
fi=fh[:-1].capitalize()
#fi is the most talkative person

#summarizing speakers
print('Speaker Summary:')
for mm in fd:
    line=line_no.get(mm,0)
    word=wordy.get(mm,0)
    print(mm[:-1].capitalize(),'—',line,'lines,',word,'words.')
    
print('Most Talkative:',fi)
    
  
    