"""Monte Carlo: how often is delirium (4+ card types in my graveyard) on by my combat on turn N.
Gauntlet can't see the graveyard, so this models only yard-filling. Mana is colourless land count
(colour questions are gauntlet's job). Same opponent model for every list, so compare lists, don't
quote absolutes."""
import random, sys, tomllib, statistics as st

# name -> (types, mv, role)
C = {
 "Patchwork Beastie": ({"artifact","creature"},1,"beastie"),
 "Rubblebelt Maverick": ({"creature"},1,"surveil2"),
 "Cenote Scout": ({"creature"},1,"explore"),
 "Fear of Missing Out": ({"enchantment","creature"},2,"rummage1"),
 "Keen-Eyed Curator": ({"creature"},2,"creature"),
 "Tarmogoyf": ({"creature"},2,"creature"),
 "Wildfire Wickerfolk": ({"artifact","creature"},2,"creature"),
 "Stingcaster Mage": ({"creature"},2,"creature"),
 "Omnivorous Flytrap": ({"creature"},3,"creature"),
 "Captain James T. Kirk": ({"creature"},3,"rummage1"),
 "Tersa Lightshatter": ({"creature"},3,"rummage2"),
 "Coati Scavenger": ({"creature"},3,"coati"),
 'Dr. Leonard "Bones" McCoy': ({"creature"},3,"regrow"),
 "Raph & Leo, Sibling Rivals": ({"creature"},3,"creature"),
 "Scarlet Spider, Ben Reilly": ({"creature"},3,"creature"),
 "Inti, Seneschal of the Sun": ({"creature"},2,"inti"),
 "Hit It!": ({"enchantment"},3,"hitit"),
 "Break Out": ({"sorcery"},2,"breakout"),
 "Rapid Rescue": ({"instant"},1,"rescue"),
 "Bushwhack": ({"sorcery"},1,"removal"),
 "Beastie Beatdown": ({"sorcery"},2,"removal"),
 "Take Out the Trash": ({"instant"},2,"removal"),
 "Essence Burn": ({"instant"},2,"removal"),
 "Torch the Tower": ({"instant"},1,"removal"),
 "Overprotect": ({"instant"},2,"trick"),
 "Violent Urge": ({"instant"},1,"trick"),
 "Great Train Heist": ({"instant"},4,"trick"),
 "Soul-Guide Lantern": ({"artifact"},1,"lantern"),
 "Kraven's Last Hunt": ({"enchantment"},4,"kraven"),
 "Amok Time": ({"enchantment"},3,"saga"),
 "Balustrade Wurm": ({"creature"},5,"creature"),
 "Hexing Squelcher": ({"creature"},2,"creature"),
 "Frenzied Baloth": ({"creature"},2,"creature"),
 "Surrak, Elusive Hunter": ({"creature"},3,"creature"),
 "Fabled Passage": ({"land"},0,"passage"),
 "Commercial District": ({"land"},0,"surveil1land"),
 # boros extra-combats shell (research/boros-extra-combats.md)
 "Elegant Parlor": ({"land"},0,"surveil1land"),
 "Fear of Surveillance": ({"enchantment","creature"},2,"fos"),
 "Cool but Rude": ({"enchantment"},2,"inti"),
 "Charming Scoundrel": ({"creature"},2,"rummage1"),
 "Pursue the Past": ({"sorcery"},2,"rummage1"),
 "Stormbeacon Blade": ({"artifact"},2,"creature"),
 "Anim Pakal, Thousandth Moon": ({"creature"},3,"creature"),
 "Bruse Tarl, Roving Rancher": ({"creature"},4,"creature"),
 "Daredevil, Man Without Fear": ({"creature"},4,"creature"),
 "Aurelia, the Law Above": ({"creature"},5,"creature"),
 "Unsubtle Mockery": ({"instant"},3,"removal"),
 "Your Fate Ends Here": ({"instant"},3,"removal"),
 "Tweeze": ({"instant"},3,"rummage1"),
 "Plasma Cascade": ({"instant"},3,"rummage1"),
 "Federation Outpost": ({"land"},0,"surveil1land"),
 "Quark's Bar": ({"land"},0,"surveil1land"),
 "The Naked Time": ({"enchantment"},2,"nakedtime"),
 "Agrus Kos, Spirit of Justice": ({"creature"},4,"creature"),
}
PRIO = ["nakedtime","fos","kraven","saga","lantern","inti","hitit","rummage2","rummage1","coati","regrow","breakout","creature","beastie","explore","surveil2","rescue","removal","trick"]

def load(path):
    d = tomllib.load(open(path,"rb"))
    deck = []
    for c in d["cards"]:
        if "Sideboard" in c.get("in",[]): continue
        n = c["name"]; q = c.get("qty",1)
        info = C.get(n) or (({"land"},0,"land") if "Land" in c.get("in",[]) else None)
        if info is None: sys.exit(f"unmodelled card: {n}")
        deck += [n]*q
    assert len(deck)==60, (path,len(deck))
    return deck

T = lambda n: C.get(n,({"land"},0,"land"))[0]
MV = lambda n: C.get(n,({"land"},0,"land"))[1]
ROLE = lambda n: C.get(n,({"land"},0,"land"))[2]
island = lambda n: "land" in T(n)

def ytypes(y):
    s=set()
    for n in y: s|=T(n)
    return s

def adds(n,y): return bool(T(n)-ytypes(y))

def game(deck, on_play, turns, rng, p_trade):
    lib = deck[:]; rng.shuffle(lib)
    hand = lib[:7]; lib = lib[7:]
    nl = sum(island(c) for c in hand)
    if not 2<=nl<=5:  # one London mulligan, bottom the least useful card
        lib += hand; rng.shuffle(lib); hand = lib[:7]; lib = lib[7:]
        nl = sum(island(c) for c in hand)
        worst = max(hand, key=lambda c:(island(c) if nl>3 else -island(c), MV(c)))
        hand.remove(worst); lib.append(worst)
    y=[]; bf=[]; lands=0; cast=0; deli={}; sagas=[]
    def mill(k):
        for _ in range(k):
            if lib: y.append(lib.pop(0))
    def discard(k, must):
        """discard up to k: new-type cards first, then spare lands; `must` forces at least one"""
        done=0
        for _ in range(k):
            nlh=sum(island(c) for c in hand)
            cands=[c for c in hand if adds(c,y) and (not island(c) or nlh>1)] or \
                  [c for c in hand if island(c) and nlh+lands>=5] 
            if not cands and must and done==0 and hand:
                cands=[min(hand,key=lambda c:(not island(c), PRIO.index(ROLE(c)) if not island(c) else 0))]
            if not cands: break
            c=cands[0]; hand.remove(c); y.append(c); done+=1
        return done
    for t in range(1,turns+1):
        for due,c in [x for x in sagas if x[0]==t]:  # chapter III resolved last turn cycle: saga hits the yard
            sagas.remove((due,c)); bf.remove(c); y.append(c)
            if ROLE(c)=="nakedtime":  # chapter III: sacrifice a land, which also feeds the yard a land
                l=next((b for b in bf if island(b)),None)
                if l: bf.remove(l); y.append(l); lands-=1
        if t>1 and any(c=="Patchwork Beastie" for c in bf): mill(1)
        if t>1 or not on_play:
            if lib: hand.append(lib.pop(0))
        ls=[c for c in hand if island(c)]
        if ls:
            l = "Fabled Passage" if "Fabled Passage" in ls and t>1 else ls[0]
            hand.remove(l); lands+=1
            if ROLE(l)=="passage":
                y.append(l)
                b=next((i for i,c in enumerate(lib) if c in("Forest","Mountain")),None)
                if b is not None: bf.append(lib.pop(b))
            else:
                bf.append(l)
                if ROLE(l)=="surveil1land" and lib and (adds(lib[0],y) or island(lib[0])): mill(1)
        for b in [b for b in bf if ROLE(b)=="inti"]:
            if t>=2 and discard(1,False) and lib: hand.append(lib.pop(0))  # attack trigger: discard, exile-top-and-play ~ a draw
        for b in [b for b in bf if ROLE(b)=="fos"]:
            if t>=2 and lib and (adds(lib[0],y) or island(lib[0])): mill(1)  # attack trigger: surveil 1
        mana=lands
        for b in [b for b in bf if ROLE(b)=="lantern"]:
            if mana>=1 and t>=2:  # {1},T, sac: draw - an artifact card for the yard
                mana-=1; bf.remove(b); y.append(b)
                if lib: hand.append(lib.pop(0))
        while True:
            ok=[c for c in hand if not island(c) and MV(c)<=mana
                and not (ROLE(c) in("removal","trick") and t<2)
                and not (ROLE(c)=="trick" and not any("creature" in T(b) for b in bf))]
            if not ok: break
            c=min(ok,key=lambda c:(-MV(c),PRIO.index(ROLE(c))))
            hand.remove(c); mana-=MV(c); cast+=1; r=ROLE(c)
            if T(c) & {"instant","sorcery"}: y.append(c)
            else: bf.append(c)
            if r=="rummage1": 
                if discard(1,True): 
                    if lib: hand.append(lib.pop(0))
            elif r=="rummage2":
                k=discard(2,False)
                for _ in range(k):
                    if lib: hand.append(lib.pop(0))
            elif r=="hitit":
                top=lib[:5]; lib=lib[5:]
                l=next((x for x in top if island(x)),None)
                if l: top.remove(l); bf.append(l); lands+=1
                y+=top
            elif r=="nakedtime":  # chapter I: basic Mountain onto the battlefield tapped
                b=next((i for i,x in enumerate(lib) if x=="Mountain"),None)
                if b is not None: bf.append(lib.pop(b)); lands+=1
                sagas.append((t+2,c))
            elif r in("kraven","saga"):
                if r=="kraven": mill(5)
                sagas.append((t+2,c))
            elif r=="surveil2":
                top=lib[:2]; lib=lib[2:]; keep=[]
                for x in top:
                    (y if adds(x,y) or island(x) else keep).append(x)
                lib=keep+lib
            elif r=="explore":
                if lib:
                    x=lib.pop(0)
                    if island(x): hand.append(x)
                    elif adds(x,y): y.append(x)
                    else: lib.insert(0,x)
            elif r=="breakout":
                top=lib[:6]; lib=lib[6:]
                cr=[x for x in top if "creature" in T(x)]
                if cr:
                    x=max(cr,key=MV); top.remove(x)
                    (bf if MV(x)<=2 else hand).append(x)
                lib+=top
            elif r=="rescue":
                top=lib[:2]; lib=lib[2:]
                p=[x for x in top if not T(x)&{"instant","sorcery"} and not island(x)]
                if p: top.remove(p[0]); hand.append(p[0])
                y+=top
            elif r in("coati","regrow"):
                if r=="regrow" or sum(1 for x in y if not T(x)&{"instant","sorcery"})>=4:
                    tys=ytypes(y)
                    for x in sorted([x for x in y if "creature" in T(x)],key=MV,reverse=True):
                        rest=y[:]; rest.remove(x)
                        if ytypes(rest)==tys: y.remove(x); hand.append(x); break
        deli[t]=len(ytypes(y))>=4
        deli[f"cast{t}"]=cast
        # opponent's turn: sometimes one of my creatures trades off
        crs=[b for b in bf if "creature" in T(b)]
        if t>=2 and crs and rng.random()<p_trade:
            x=rng.choice(crs); bf.remove(x); y.append(x)
    deli["hand"]=len(hand)
    return deli

def run(path, n=40000, turns=6, p_trade=0.35, seed=1):
    deck=load(path); out={}
    for seat,on_play in (("play",True),("draw",False)):
        rng=random.Random(seed); rs=[game(deck,on_play,turns,rng,p_trade) for _ in range(n)]
        out[seat]={**{f"T{t}":sum(r[t] for r in rs)/n for t in range(2,turns+1)},
                   "spells_by_T5":st.mean(r["cast5"] for r in rs),"hand_T6":st.mean(r["hand"] for r in rs)}
    return out

if __name__=="__main__":
    for p in sys.argv[1:]:
        r=run(p)
        for seat,v in r.items():
            print(f"{p.split('/')[-1]:22} {seat:4} "+"  ".join(f"{k}:{v[k]:.3f}" if k.startswith("T") else f"{k}:{v[k]:.2f}" for k in v))
