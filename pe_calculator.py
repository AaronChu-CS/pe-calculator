import sys
def trying(x):
    while True:
        try:
            int1 = float(input(x))
            return int1
        except ValueError:
            print("Error, please enter a number")

    
stock = input("Enter ticker: ")
stock_price = round(trying("Enter the stock price: "),2)
stock_eps = round(trying("Enter the forward EPS: "),2)
if stock_eps<=0:
    sys.exit("Zero or negative EPS yields lower chance of profitability")
stock_pe = round(trying(stock_price/stock_eps))
peers = {}
peer_count = trying(int(input("Enter amount of peers of ticker: ")))
for i in range(peer_count):
    peer = input(f"Peer {i+1}: ")
    peer_price = round(trying(f"Enter price of {peer}: "),2)
    peer_eps = round(trying(f"Enter EPS of {peer}: "),2)
    if peer_eps<=0:
        print(f"{peer} EPS is lower than 0, skipping")
        continue
    peer_pe = peer_price/peer_eps
    peers[peer] = peer_pe
avg_peer_pe = 0
if len(peers)>=1:
    avg_peer_pe = round(sum(peers.values())/len(peers),2)
pe_tag = "in line"
if stock_pe<(avg_peer_pe * 0.9):
    pe_tag = "cheap"
elif stock_pe>(avg_peer_pe*1.1):
    pe_tag = "pricey"
elif avg_peer_pe == 0:
    pe_tag = "No Peers"
earnings_yield = round(100/stock_pe,2)
bond_rate = trying(round(float(input("Enter bond rate: ")),2))
pts = round(earnings_yield - bond_rate,2)
pts_tag = "above"
if pts < 0:
    pts_tag = "below"
growth_rate = float(input("Enter growth rate: "))
peg_tag = "fair"
if growth_rate > 0:
    peg = round((stock_pe/growth_rate),2)
    if peg>2:
        peg_tag = "pricey"
    elif peg<1:
        peg_tag = "cheap"

print(f"{stock} report")
print(f"Forward P/E: {stock_pe} (peers {avg_peer_pe}): {pe_tag}")
print(f"Earnings yield: {earnings_yield}% vs bond {bond_rate}%: {abs(pts)} points {pts_tag}")
if growth_rate>0:
    print(f"PEG: {peg}: {peg_tag}")
else:
    print("PEG isn't meaningful")







    



