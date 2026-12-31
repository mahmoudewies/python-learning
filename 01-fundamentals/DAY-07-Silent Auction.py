#=================================================================
# PROJECT: Silent Auction
# CATEGORY: Python Fundamentals
#=================================================================
# LEARNING FOCUS:
# [01] Dictionaries       -> Store Bidders & Their Bids
# [02] While Loops        -> Collect Multiple Bids
# [03] For Loops          -> Find the Highest Bid
# [04] Conditional Logic  -> Compare Bids
#=================================================================
logo = '''
                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\\
                       .-------------.
                      /_______________\\
'''
print(logo)
print("="*65)
print ("               Welcome To Silent Auction Project")
print("="*65)

#------------------------- INITIALIZATION -------------------------

bidders = {}
continue_bidding = "yes"
highest_bid = 0
winner = ""


#------------------------- COLLECT BIDS ---------------------------

while continue_bidding == "yes":

    name = input("What's your name?\n").upper()
    bid = int(input("What's your bid?\n"))

    # Store the bidder's name and bid
    bidders[name] = bid

    # Ask if there are more bidders
    continue_bidding = input(
        "Are there any other bidders? Yes or No:\n"
    ).lower()


#------------------------- FIND THE WINNER ------------------------

for bidder in bidders:

    if highest_bid < bidders[bidder]:
        highest_bid = bidders[bidder]
        winners = [bidder]

    elif highest_bid == bidders[bidder]:
        winners.append(bidder)


#------------------------- DISPLAY RESULTS ------------------------

print(f"{winners[0]} is the winner with a bid worth {highest_bid}.")

#=================================================================
# END OF PROJECT
#=================================================================
