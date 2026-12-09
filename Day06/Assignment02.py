customers = [
    "  aRuN kumAR  ",
    " MEERA ",
    "john doe  ",
    "  PRIYA sharma "
]

clean_data = [
    custdata.strip().title() for custdata in customers
]
print (clean_data)
