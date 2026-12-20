import io,sys
for p in sys.argv[1:]:
    v=io.open(p,encoding='utf-8').read().strip(); h=0
    for ch in v: h=(h*31+ord(ch))&0xffffffff
    print(p,len(v),h)
