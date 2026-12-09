def analyse_transactions(transactions):
    print("Displaying the transaction list",transactions)
    total_amount = 0
    exceed_count=0

    for amount in transactions:
        total_amount+=amount
        if amount > 50000:
            exceed_count+=1

    return(total_amount,len(transactions),exceed_count)

tot_amt,len_trans,exceed_cnt = analyse_transactions([500, 15000, 55000, 120000, 2500])

print("Total Transaction amount is",tot_amt)
print("Number of Transactions are",len_trans)
print("Number of transactions exceeding 50000 are",exceed_cnt)