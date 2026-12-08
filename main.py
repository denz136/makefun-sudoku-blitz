import os
IN = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
OUT = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
def solve(pz):
    rows=[0]*9; cols=[0]*9; boxes=[0]*9; empt=[]
    for i,c in enumerate(pz):
        if c=='.': empt.append(i); continue
        b=1<<(ord(c)-49); r=i//9; cl=i%9
        rows[r]|=b; cols[cl]|=b; boxes[(r//3)*3+cl//3]|=b
    FULL=0x1FF
    def bt():
        if not empt: return True
        best=-1; bcand=0; bc=10
        for k,i in enumerate(empt):
            r=i//9; cl=i%9; bx=(r//3)*3+cl//3
            cand=FULL & ~(rows[r]|cols[cl]|boxes[bx])
            if cand==0: return False
            c=bin(cand).count('1')
            if c<bc: bc=c; bcand=cand; best=k
            if c==1: break
        i=empt[best]; empt[best]=empt[-1]; empt.pop()
        r=i//9; cl=i%9; bx=(r//3)*3+cl//3
        c=bcand
        while c:
            b=c&-c; c-=b
            pz[i]=chr((b.bit_length()-1)+49)
            rows[r]|=b; cols[cl]|=b; boxes[bx]|=b
            if bt(): return True
            rows[r]^=b; cols[cl]^=b; boxes[bx]^=b
            pz[i]='.'
        empt.append(i)
        return False
    bt()
def main():
    fid=os.listdir(IN)[0]
    data=open(os.path.join(IN,fid)).read().split()
    t=int(data[0]); out=[]
    for k in range(1,t+1):
        pz=list(data[k]); solve(pz); out.append(''.join(pz))
    name=fid.rsplit('.',1)[0]+'.out'
    open(os.path.join(OUT,name),'w').write('\n'.join(out)+'\n')
main()
