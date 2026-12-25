stock = input("Enter ticker: ")
stock_price = round(float(input("Enter the stock price: ")),2)
stock_eps = float(input("Enter the forward EPS: "))
stock_pe = round(stock_price/stock_eps,2)
peers = {}
peer_count = int(input("Enter amount of peers of ticker: "))
for i in range(peer_count):
    peer = input(f"Peer {i+1}: ")
    peer_price = round(float(input(f"Enter price of {peer}: ")), 2)
    peer_eps = int(input(f"Enter EPS of {peer}: "))
    peer_pe = peer_price/peer_eps
    peers[peer_pe] = peer

avg_peer_pe = round(sum(peers.keys())/len(peers),2)
pe_tag = "in line"
if stock_pe<(avg_peer_pe * 0.9):
    pe_tag = "Cheap"
elif stock_pe>(avg_peer_pe*1.1):
    pe_tag = "Pricey"
earnings_yield = round(1/stock_pe,2)
bond_rate = round(float(input("Enter bond rate: ")),2)
pts = round(earnings_yield - bond_rate,2)
pts_tag = "above"
if pts < 0:
    pts_tag = "below"
growth_rate = float(input("Enter growth rate: "))
peg = round((stock_pe/growth_rate),2)
peg_tag = "fair"
if peg>2:
    peg_tag = "pricey"
elif peg<1:
    peg_tag = "cheap"

print(f"{stock} report")
print(f"Forward P/E: {stock_pe} (peers {avg_peer_pe}): {pe_tag}")
print(f"Earnings yield: {earnings_yield}% vs bond {bond_rate}%: {pts} points {pts_tag}")
print(f"PEG: {peg}: {peg_tag}")







    



