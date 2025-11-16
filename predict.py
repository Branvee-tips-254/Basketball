import random
from datetime import datetime

# ---------------------------
# CONFIG — Editable
# ---------------------------

TEAM_A = "Lakers"
TEAM_B = "Celtics"

OFF_A = 115
OFF_B = 110

DEF_A = 112
DEF_B = 109

PACE = 99
SIMS = 6000

MARGIN_BUCKETS = [
    (1, 5),(6, 10),(11, 15),(16, 20),(21, 25),(26, 30),(31, 999)
]

# ---------------------------
# SIMULATION ENGINE
# ---------------------------

def expected_ppp(off, opp_def):
    return ((off + (100 - opp_def)) / 200) * 1.1

def simulate_possession(ppp):
    return random.choice([0,1,2,3]) if random.random() < ppp else 0

def simulate_game():
    pppA = expected_ppp(OFF_A, DEF_B)
    pppB = expected_ppp(OFF_B, DEF_A)

    half_poss = int(PACE/2)
    full_poss = PACE

    # First scorer
    first_team = random.choice(["A","B"])
    first = "A" if (first_team=="A" and random.random()<pppA) else \
            "B" if (first_team=="B" and random.random()<pppB) else \
            ("B" if first_team=="A" else "A")

    # Halftime
    htA = htB = 0
    for _ in range(half_poss):
        htA += simulate_possession(pppA)
        htB += simulate_possession(pppB)
    ht = "A" if htA>htB else "B" if htB>htA else random.choice(["A","B"])

    # Fulltime
    ftA = ftB = 0
    for _ in range(full_poss):
        ftA += simulate_possession(pppA)
        ftB += simulate_possession(pppB)
    while ftA==ftB:  # Overtime
        ftA += simulate_possession(pppA)
        ftB += simulate_possession(pppB)
    ft = "A" if ftA>ftB else "B"

    # Quarter winners
    Q = 4
    q_scoresA = [simulate_possession(pppA)*int(full_poss/Q) for _ in range(Q)]
    q_scoresB = [simulate_possession(pppB)*int(full_poss/Q) for _ in range(Q)]
    quarters = ["A" if q_scoresA[i]>q_scoresB[i] else "B" if q_scoresB[i]>q_scoresA[i] else random.choice(["A","B"]) for i in range(Q)]

    # Race to points
    race20 = "A" if ftA>=20 and ftA<ftB else "B"
    race30 = "A" if ftA>=30 and ftA<ftB else "B"
    race50 = "A" if ftA>=50 and ftA<ftB else "B"

    return first, ht, ft, ftA, ftB, quarters, (race20,race30,race50)

def bucket_margin(diff):
    adiff = abs(diff)
    for lo, hi in MARGIN_BUCKETS:
        if lo <= adiff <= hi:
            return f"{lo}-{hi}" if hi!=999 else f"{lo}+"
    return "Unknown"

def run_simulations():
    results = {
        "first_A":0,"first_B":0,"ht_A":0,"ht_B":0,
        "ft_A":0,"ft_B":0,"HTFT_AA":0,"HTFT_AB":0,"HTFT_BA":0,"HTFT_BB":0,
        "margin_A":{}, "margin_B":{}, "any_31_plus":0,
        "quarters":[0,0,0,0], "race_to_20_A":0,"race_to_20_B":0,
        "race_to_30_A":0,"race_to_30_B":0,"race_to_50_A":0,"race_to_50_B":0
    }

    for lo,hi in MARGIN_BUCKETS:
        key=f"{lo}-{hi}" if hi!=999 else f"{lo}+"
        results["margin_A"][key]=0
        results["margin_B"][key]=0

    for _ in range(SIMS):
        first, ht, ft, sA, sB, quarters, race = simulate_game()
        results["first_A" if first=="A" else "first_B"]+=1
        results["ht_A" if ht=="A" else "ht_B"]+=1
        results["ft_A" if ft=="A" else "ft_B"]+=1
        results[f"HTFT_{ht}{ft}"]+=1
        diff=sA-sB
        bucket=bucket_margin(diff)
        if diff>0: results["margin_A"][bucket]+=1
        else: results["margin_B"][bucket]+=1
        if abs(diff)>=31: results["any_31_plus"]+=1
        for i,q in enumerate(quarters): results["quarters"][i]+=1 if q=="A" else 0
        r20,r30,r50=race
        results[f"race_to_20_A" if r20=="A" else "race_to_20_B"]+=1
        results[f"race_to_30_A" if r30=="A" else "race_to_30_B"]+=1
        results[f"race_to_50_A" if r50=="A" else "race_to_50_B"]+=1

    pct=lambda x: round((x/SIMS)*100,2)
    for k in ["first_A","first_B","ht_A","ht_B","ft_A","ft_B","HTFT_AA","HTFT_AB","HTFT_BA","HTFT_BB","any_31_plus","race_to_20_A","race_to_20_B","race_to_30_A","race_to_30_B","race_to_50_A","race_to_50_B"]:
        results[k]=pct(results[k])
    for k in results["margin_A"]: results["margin_A"][k]=pct(results["margin_A"][k])
    for k in results["margin_B"]: results["margin_B"][k]=pct(results["margin_B"][k])
    for i in range(4): results["quarters"][i]=pct(results["quarters"][i])

    return {
        "teams":{"A":TEAM_A,"B":TEAM_B},
        "timestamp":str(datetime.utcnow()),
        "results":results
    }