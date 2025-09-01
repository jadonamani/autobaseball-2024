def monkeys1baa():
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
    #print (hits1)
    #print (atbats1)
    baa1 = int(float(hits1)) / int(float(atbats1))
    formatbaa1 = str(baa1)
    avg1 = formatbaa1[2:5]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[0, 'Ba'] = avg1
    df.to_csv("monkeys.csv", index=False)
def monkeys2baa():
    import csv
    with open('monkeys.csv') as test2:
        csv_reader = csv.reader(test2)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
    #print (hits2)
    #print (atbats2)
    baa2 = int(float(hits2)) / int(float(atbats2))
    formatbaa2 = str(baa2)
    avg2 = formatbaa2[2:5]
    #print (avg2)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[1, 'Ba'] = avg2
    df.to_csv("monkeys.csv", index=False)
def monkeys3baa():
    import csv
    with open('monkeys.csv') as test3:
        csv_reader = csv.reader(test3)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
    #print (hits3)
    #print (atbats3)
    baa3 = int(float(hits3)) / int(float(atbats3))
    formatbaa3 = str(baa3)
    avg3 = formatbaa3[2:5]
    #print (avg3)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[2, 'Ba'] = avg3
    df.to_csv("monkeys.csv", index=False)
def monkeys4baa():
    import csv
    with open('monkeys.csv') as test4:
        csv_reader = csv.reader(test4)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
    #print (hits4)
    #print (atbats4)
    baa4 = int(float(hits4)) / int(float(atbats4))
    formatbaa4 = str(baa4)
    avg4 = formatbaa4[2:5]
    #print (avg4)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[3, 'Ba'] = avg4
    df.to_csv("monkeys.csv", index=False)
def monkeys5baa():
    import csv
    with open('monkeys.csv') as test5:
        csv_reader = csv.reader(test5)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
    #print (hits5)
    #print (atbats5)
    baa5 = int(float(hits5)) / int(float(atbats5))
    formatbaa5 = str(baa5)
    avg5 = formatbaa5[2:5]
    #print (avg5)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[4, 'Ba'] = avg5
    df.to_csv("monkeys.csv", index=False)
def monkeys6baa():
    import csv
    with open('monkeys.csv') as test6:
        csv_reader = csv.reader(test6)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
    #print (hits6)
    #print (atbats6)
    baa6 = int(float(hits6)) / int(float(atbats6))
    formatbaa6 = str(baa6)
    avg6 = formatbaa6[2:5]
    #print (avg6)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[5, 'Ba'] = avg6
    df.to_csv("monkeys.csv", index=False)
def monkeys7baa():
    import csv
    with open('monkeys.csv') as test7:
        csv_reader = csv.reader(test7)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
    #print (hits7)
    #print (atbats7)
    baa7 = int(float(hits7)) / int(float(atbats7))
    formatbaa7 = str(baa7)
    avg7 = formatbaa7[2:5]
    #print (avg7)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[6, 'Ba'] = avg7
    df.to_csv("monkeys.csv", index=False)
def monkeys8baa():
    import csv
    with open('monkeys.csv') as test8:
        csv_reader = csv.reader(test8)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
    #print (hits8)
    #print (atbats8)
    baa8 = int(float(hits8)) / int(float(atbats8))
    formatbaa8 = str(baa8)
    avg8 = formatbaa8[2:5]
    #print (avg8)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[7, 'Ba'] = avg8
    df.to_csv("monkeys.csv", index=False)
def monkeys9baa():
    import csv
    with open('monkeys.csv') as test9:
        csv_reader = csv.reader(test9)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
    #print (hits9)
    #print (atbats9)
    baa9 = int(float(hits9)) / int(float(atbats9))
    formatbaa9 = str(baa9)
    avg9 = formatbaa9[2:5]
    #print (avg9)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[8, 'Ba'] = avg9
    df.to_csv("monkeys.csv", index=False)
def monkeys1obp():
    global obp1
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
            if index == 1:
                walks1 =(row[4])
    #print (hits1)
    #print (atbats1)
    #print (walks1)
    obp1 = (int(float(hits1)) + int(float(walks1))) / (int(float(atbats1)) + int(float(walks1)))
    formatobp1 = str(obp1)
    OBP1 = formatobp1[2:5]
    #print (OBP1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[0, 'Obp'] = OBP1
    df.to_csv("monkeys.csv", index=False)
def monkeys2obp():
    global obp2
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
            if index == 2:
                walks2 =(row[4])
    #print (hits2)
    #print (atbats2)
    #print (walks2)
    obp2 = (int(float(hits2)) + int(float(walks2))) / (int(float(atbats2)) + int(float(walks2)))
    formatobp2 = str(obp2)
    OBP2 = formatobp2[2:5]
    #print (OBP2)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[1, 'Obp'] = OBP2
    df.to_csv("monkeys.csv", index=False)
def monkeys3obp():
    global obp3
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
            if index == 3:
                walks3 =(row[4])
    #print (hits3)
    #print (atbats3)
    #print (walks3)
    obp3 = (int(float(hits3)) + int(float(walks3))) / (int(float(atbats3)) + int(float(walks3)))
    formatobp3 = str(obp3)
    OBP3 = formatobp3[2:5]
    #print (OBP3)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[2, 'Obp'] = OBP3
    df.to_csv("monkeys.csv", index=False)
def monkeys4obp():
    global obp4
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
            if index == 4:
                walks4 =(row[4])
    #print (hits4)
    #print (atbats4)
    #print (walks4)
    obp4 = (int(float(hits4)) + int(float(walks4))) / (int(float(atbats4)) + int(float(walks4)))
    formatobp4 = str(obp4)
    OBP4 = formatobp4[2:5]
    #print (OBP4)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[3, 'Obp'] = OBP4
    df.to_csv("monkeys.csv", index=False)
def monkeys5obp():
    global obp5
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
            if index == 5:
                walks5 =(row[4])
    #print (hits5)
    #print (atbats5)
    #print (walks5)
    obp5 = (int(float(hits5)) + int(float(walks5))) / (int(float(atbats5)) + int(float(walks5)))
    formatobp5 = str(obp5)
    OBP5 = formatobp5[2:5]
    #print (OBP5)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[4, 'Obp'] = OBP5
    df.to_csv("monkeys.csv", index=False)
def monkeys6obp():
    global obp6
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
            if index == 6:
                walks6 =(row[4])
    #print (hits6)
    #print (atbats6)
    #print (walks6)
    obp6 = (int(float(hits6)) + int(float(walks6))) / (int(float(atbats6)) + int(float(walks6)))
    formatobp6 = str(obp6)
    OBP6 = formatobp6[2:5]
    #print (OBP6)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[5, 'Obp'] = OBP6
    df.to_csv("monkeys.csv", index=False)
def monkeys7obp():
    global obp7
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
            if index == 7:
                walks7 =(row[4])
    #print (hits7)
    #print (atbats7)
    #print (walks7)
    obp7 = (int(float(hits7)) + int(float(walks7))) / (int(float(atbats7)) + int(float(walks7)))
    formatobp7 = str(obp7)
    OBP7 = formatobp7[2:5]
    #print (OBP7)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[6, 'Obp'] = OBP7
    df.to_csv("monkeys.csv", index=False)
def monkeys8obp():
    global obp8
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
            if index == 8:
                walks8 =(row[4])
    #print (hits8)
    #print (atbats8)
    #print (walks8)
    obp8 = (int(float(hits8)) + int(float(walks8))) / (int(float(atbats8)) + int(float(walks8)))
    formatobp8 = str(obp8)
    OBP8 = formatobp8[2:5]
    #print (OBP8)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[7, 'Obp'] = OBP8
    df.to_csv("monkeys.csv", index=False)
def monkeys9obp():
    global obp9
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
            if index == 9:
                walks9 =(row[4])
    #print (hits9)
    #print (atbats9)
    #print (walks9)
    obp9 = (int(float(hits9)) + int(float(walks9))) / (int(float(atbats9)) + int(float(walks9)))
    formatobp9 = str(obp9)
    OBP9 = formatobp9[2:5]
    #print (OBP9)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[8, 'Obp'] = OBP9
    df.to_csv("monkeys.csv", index=False)
def monkeys1slg():
    global slg1
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                singles1 =(row[5])
            if index == 1:
                doubles1 =(row[6])
            if index == 1:
                triples1 =(row[7])
            if index == 1:
                hrs1 =(row[3])
            if index == 1:
                atbats1 =(row[2])
    #print (singles1)
    #print (doubles1)
    #print (triples1)
    #print (hrs1)
    #print (atbats1)
    slg1 = ((int(float(singles1))) + (int(float(doubles1))*2) + (int(float(triples1))*3) + (int(float(hrs1))*4)) / int(float(atbats1))
    formatobp1 = str(slg1)
    SLG1 = formatobp1[2:5]
    #print (SLG1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[0, 'Slg'] = SLG1
    df.to_csv("monkeys.csv", index=False)
def monkeys2slg():
    global slg2
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                singles2 =(row[5])
            if index == 2:
                doubles2 =(row[6])
            if index == 2:
                triples2 =(row[7])
            if index == 2:
                hrs2 =(row[3])
            if index == 2:
                atbats2 =(row[2])
    #print (singles2)
    #print (doubles2)
    #print (triples2)
    #print (hrs2)
    #print (atbats2)
    slg2 = ((int(float(singles2))) + (int(float(doubles2))*2) + (int(float(triples2))*3) + (int(float(hrs2))*4)) / int(float(atbats2))
    formatobp2 = str(slg2)
    SLG2 = formatobp2[2:5]
    #print (SLG2)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[1, 'Slg'] = SLG2
    df.to_csv("monkeys.csv", index=False)
def monkeys3slg():
    global slg3
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                singles3 =(row[5])
            if index == 3:
                doubles3 =(row[6])
            if index == 3:
                triples3 =(row[7])
            if index == 3:
                hrs3 =(row[3])
            if index == 3:
                atbats3 =(row[2])
    #print (singles3)
    #print (doubles3)
    #print (triples3)
    #print (hrs3)
    #print (atbats3)
    slg3 = ((int(float(singles3))) + (int(float(doubles3))*2) + (int(float(triples3))*3) + (int(float(hrs3))*4)) / int(float(atbats3))
    formatobp3 = str(slg3)
    SLG3 = formatobp3[2:5]
    #print (SLG3)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[2, 'Slg'] = SLG3
    df.to_csv("monkeys.csv", index=False)
def monkeys4slg():
    global slg4
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                singles4 =(row[5])
            if index == 4:
                doubles4 =(row[6])
            if index == 4:
                triples4 =(row[7])
            if index == 4:
                hrs4 =(row[3])
            if index == 4:
                atbats4 =(row[2])
    #print (singles4)
    #print (doubles4)
    #print (triples4)
    #print (hrs4)
    #print (atbats4)
    slg4 = ((int(float(singles4))) + (int(float(doubles4))*2) + (int(float(triples4))*3) + (int(float(hrs4))*4)) / int(float(atbats4))
    formatobp4 = str(slg4)
    SLG4 = formatobp4[2:5]
    #print (SLG4)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[3, 'Slg'] = SLG4
    df.to_csv("monkeys.csv", index=False)
def monkeys5slg():
    global slg5
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                singles5 =(row[5])
            if index == 5:
                doubles5 =(row[6])
            if index == 5:
                triples5 =(row[7])
            if index == 5:
                hrs5 =(row[3])
            if index == 5:
                atbats5 =(row[2])
    #print (singles5)
    #print (doubles5)
    #print (triples5)
    #print (hrs5)
    #print (atbats5)
    slg5 = ((int(float(singles5))) + (int(float(doubles5))*2) + (int(float(triples5))*3) + (int(float(hrs5))*4)) / int(float(atbats5))
    formatobp5 = str(slg5)
    SLG5 = formatobp5[2:5]
    #print (SLG5)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[4, 'Slg'] = SLG5
    df.to_csv("monkeys.csv", index=False)
def monkeys6slg():
    global slg6
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                singles6 =(row[5])
            if index == 6:
                doubles6 =(row[6])
            if index == 6:
                triples6 =(row[7])
            if index == 6:
                hrs6 =(row[3])
            if index == 6:
                atbats6 =(row[2])
    #print (singles6)
    #print (doubles6)
    #print (triples6)
    #print (hrs6)
    #print (atbats6)
    slg6 = ((int(float(singles6))) + (int(float(doubles6))*2) + (int(float(triples6))*3) + (int(float(hrs6))*4)) / int(float(atbats6))
    formatobp6 = str(slg6)
    SLG6 = formatobp6[2:5]
    #print (SLG6)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[5, 'Slg'] = SLG6
    df.to_csv("monkeys.csv", index=False)
def monkeys7slg():
    global slg7
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                singles7 =(row[5])
            if index == 7:
                doubles7 =(row[6])
            if index == 7:
                triples7 =(row[7])
            if index == 7:
                hrs7 =(row[3])
            if index == 7:
                atbats7 =(row[2])
    #print (singles7)
    #print (doubles7)
    #print (triples7)
    #print (hrs7)
    #print (atbats7)
    slg7 = ((int(float(singles7))) + (int(float(doubles7))*2) + (int(float(triples7))*3) + (int(float(hrs7))*4)) / int(float(atbats7))
    formatobp7 = str(slg7)
    SLG7 = formatobp7[2:5]
    #print (SLG7)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[6, 'Slg'] = SLG7
    df.to_csv("monkeys.csv", index=False)
def monkeys8slg():
    global slg8
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                singles8 =(row[5])
            if index == 8:
                doubles8 =(row[6])
            if index == 8:
                triples8 =(row[7])
            if index == 8:
                hrs8 =(row[3])
            if index == 8:
                atbats8 =(row[2])
    #print (singles8)
    #print (doubles8)
    #print (triples8)
    #print (hrs8)
    #print (atbats8)
    slg8 = ((int(float(singles8))) + (int(float(doubles8))*2) + (int(float(triples8))*3) + (int(float(hrs8))*4)) / int(float(atbats8))
    formatobp8 = str(slg8)
    SLG8 = formatobp8[2:5]
    #print (SLG8)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[7, 'Slg'] = SLG8
    df.to_csv("monkeys.csv", index=False)
def monkeys9slg():
    global slg9
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                singles9 =(row[5])
            if index == 9:
                doubles9 =(row[6])
            if index == 9:
                triples9 =(row[7])
            if index == 9:
                hrs9 =(row[3])
            if index == 9:
                atbats9 =(row[2])
    #print (singles9)
    #print (doubles9)
    #print (triples9)
    #print (hrs9)
    #print (atbats9)
    slg9 = ((int(float(singles9))) + (int(float(doubles9))*2) + (int(float(triples9))*3) + (int(float(hrs9))*4)) / int(float(atbats9))
    formatobp9 = str(slg9)
    SLG9 = formatobp9[2:5]
    #print (SLG9)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[8, 'Slg'] = SLG9
    df.to_csv("monkeys.csv", index=False)
def monkeys1ops():
    ops1 = obp1 + slg1
    formatops1 = str(ops1)
    OPS1 = formatops1[0:5]
    #print (OPS1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[0, 'Ops'] = float(OPS1)
    df.to_csv("monkeys.csv", index=False)
def monkeys2ops():
    ops2 = obp2 + slg2
    formatops2 = str(ops2)
    OPS2 = formatops2[0:5]
    #print (OPS2)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[1, 'Ops'] = float(OPS2)
    df.to_csv("monkeys.csv", index=False)
def monkeys3ops():
    ops3 = obp3 + slg3
    formatops3 = str(ops3)
    OPS3 = formatops3[0:5]
    #print (OPS3)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[2, 'Ops'] = float(OPS3)
    df.to_csv("monkeys.csv", index=False)
def monkeys4ops():
    ops4 = obp4 + slg4
    formatops4 = str(ops4)
    OPS4 = formatops4[0:5]
    #print (OPS4)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[3, 'Ops'] = float(OPS4)
    df.to_csv("monkeys.csv", index=False)
def monkeys5ops():
    ops5 = obp5 + slg5
    formatops5 = str(ops5)
    OPS5 = formatops5[0:5]
    #print (OPS5)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[4, 'Ops'] = float(OPS5)
    df.to_csv("monkeys.csv", index=False)
def monkeys6ops():
    ops6 = obp6 + slg6
    formatops6 = str(ops6)
    OPS6 = formatops6[0:5]
    #print (OPS6)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[5, 'Ops'] = float(OPS6)
    df.to_csv("monkeys.csv", index=False)
def monkeys7ops():
    ops7 = obp7 + slg7
    formatops7 = str(ops7)
    OPS7 = formatops7[0:5]
    #print (OPS7)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[6, 'Ops'] = float(OPS7)
    df.to_csv("monkeys.csv", index=False)
def monkeys8ops():
    ops8 = obp8 + slg8
    formatops8 = str(ops8)
    OPS8 = formatops8[0:5]
    #print (OPS8)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[7, 'Ops'] = float(OPS8)
    df.to_csv("monkeys.csv", index=False)
def monkeys9ops():
    ops9 = obp9 + slg9
    formatops9 = str(ops9)
    OPS9 = formatops9[0:5]
    #print (OPS9)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[8, 'Ops'] = float(OPS9)
    df.to_csv("monkeys.csv", index=False)
def manitees1baa():
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
    #print (hits1)
    #print (atbats1)
    baa1 = int(float(hits1)) / int(float(atbats1))
    formatbaa1 = str(baa1)
    avg1 = formatbaa1[2:5]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[0, 'Ba'] = avg1
    df.to_csv("manitees.csv", index=False)
def manitees2baa():
    import csv
    with open('manitees.csv') as test2:
        csv_reader = csv.reader(test2)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
    #print (hits2)
    #print (atbats2)
    baa2 = int(float(hits2)) / int(float(atbats2))
    formatbaa2 = str(baa2)
    avg2 = formatbaa2[2:5]
    #print (avg2)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[1, 'Ba'] = avg2
    df.to_csv("manitees.csv", index=False)
def manitees3baa():
    import csv
    with open('manitees.csv') as test3:
        csv_reader = csv.reader(test3)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
    #print (hits3)
    #print (atbats3)
    baa3 = int(float(hits3)) / int(float(atbats3))
    formatbaa3 = str(baa3)
    avg3 = formatbaa3[2:5]
    #print (avg3)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[2, 'Ba'] = avg3
    df.to_csv("manitees.csv", index=False)
def manitees4baa():
    import csv
    with open('manitees.csv') as test4:
        csv_reader = csv.reader(test4)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
    #print (hits4)
    #print (atbats4)
    baa4 = int(float(hits4)) / int(float(atbats4))
    formatbaa4 = str(baa4)
    avg4 = formatbaa4[2:5]
    #print (avg4)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[3, 'Ba'] = avg4
    df.to_csv("manitees.csv", index=False)
def manitees5baa():
    import csv
    with open('manitees.csv') as test5:
        csv_reader = csv.reader(test5)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
    #print (hits5)
    #print (atbats5)
    baa5 = int(float(hits5)) / int(float(atbats5))
    formatbaa5 = str(baa5)
    avg5 = formatbaa5[2:5]
    #print (avg5)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[4, 'Ba'] = avg5
    df.to_csv("manitees.csv", index=False)
def manitees6baa():
    import csv
    with open('manitees.csv') as test6:
        csv_reader = csv.reader(test6)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
    #print (hits6)
    #print (atbats6)
    baa6 = int(float(hits6)) / int(float(atbats6))
    formatbaa6 = str(baa6)
    avg6 = formatbaa6[2:5]
    #print (avg6)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[5, 'Ba'] = avg6
    df.to_csv("manitees.csv", index=False)
def manitees7baa():
    import csv
    with open('manitees.csv') as test7:
        csv_reader = csv.reader(test7)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
    #print (hits7)
    #print (atbats7)
    baa7 = int(float(hits7)) / int(float(atbats7))
    formatbaa7 = str(baa7)
    avg7 = formatbaa7[2:5]
    #print (avg7)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[6, 'Ba'] = avg7
    df.to_csv("manitees.csv", index=False)
def manitees8baa():
    import csv
    with open('manitees.csv') as test8:
        csv_reader = csv.reader(test8)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
    #print (hits8)
    #print (atbats8)
    baa8 = int(float(hits8)) / int(float(atbats8))
    formatbaa8 = str(baa8)
    avg8 = formatbaa8[2:5]
    #print (avg8)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[7, 'Ba'] = avg8
    df.to_csv("manitees.csv", index=False)
def manitees9baa():
    import csv
    with open('manitees.csv') as test9:
        csv_reader = csv.reader(test9)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
    #print (hits9)
    #print (atbats9)
    baa9 = int(float(hits9)) / int(float(atbats9))
    formatbaa9 = str(baa9)
    avg9 = formatbaa9[2:5]
    #print (avg9)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[8, 'Ba'] = avg9
    df.to_csv("manitees.csv", index=False)
def manitees1obp():
    global obp1
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
            if index == 1:
                walks1 =(row[4])
    #print (hits1)
    #print (atbats1)
    #print (walks1)
    obp1 = (int(float(hits1)) + int(float(walks1))) / (int(float(atbats1)) + int(float(walks1)))
    formatobp1 = str(obp1)
    OBP1 = formatobp1[2:5]
    #print (OBP1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[0, 'Obp'] = OBP1
    df.to_csv("manitees.csv", index=False)
def manitees2obp():
    global obp2
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
            if index == 2:
                walks2 =(row[4])
    #print (hits2)
    #print (atbats2)
    #print (walks2)
    obp2 = (int(float(hits2)) + int(float(walks2))) / (int(float(atbats2)) + int(float(walks2)))
    formatobp2 = str(obp2)
    OBP2 = formatobp2[2:5]
    #print (OBP2)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[1, 'Obp'] = OBP2
    df.to_csv("manitees.csv", index=False)
def manitees3obp():
    global obp3
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
            if index == 3:
                walks3 =(row[4])
    #print (hits3)
    #print (atbats3)
    #print (walks3)
    obp3 = (int(float(hits3)) + int(float(walks3))) / (int(float(atbats3)) + int(float(walks3)))
    formatobp3 = str(obp3)
    OBP3 = formatobp3[2:5]
    #print (OBP3)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[2, 'Obp'] = OBP3
    df.to_csv("manitees.csv", index=False)
def manitees4obp():
    global obp4
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
            if index == 4:
                walks4 =(row[4])
    #print (hits4)
    #print (atbats4)
    #print (walks4)
    obp4 = (int(float(hits4)) + int(float(walks4))) / (int(float(atbats4)) + int(float(walks4)))
    formatobp4 = str(obp4)
    OBP4 = formatobp4[2:5]
    #print (OBP4)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[3, 'Obp'] = OBP4
    df.to_csv("manitees.csv", index=False)
def manitees5obp():
    global obp5
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
            if index == 5:
                walks5 =(row[4])
    #print (hits5)
    #print (atbats5)
    #print (walks5)
    obp5 = (int(float(hits5)) + int(float(walks5))) / (int(float(atbats5)) + int(float(walks5)))
    formatobp5 = str(obp5)
    OBP5 = formatobp5[2:5]
    #print (OBP5)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[4, 'Obp'] = OBP5
    df.to_csv("manitees.csv", index=False)
def manitees6obp():
    global obp6
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
            if index == 6:
                walks6 =(row[4])
    #print (hits6)
    #print (atbats6)
    #print (walks6)
    obp6 = (int(float(hits6)) + int(float(walks6))) / (int(float(atbats6)) + int(float(walks6)))
    formatobp6 = str(obp6)
    OBP6 = formatobp6[2:5]
    #print (OBP6)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[5, 'Obp'] = OBP6
    df.to_csv("manitees.csv", index=False)
def manitees7obp():
    global obp7
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
            if index == 7:
                walks7 =(row[4])
    #print (hits7)
    #print (atbats7)
    #print (walks7)
    obp7 = (int(float(hits7)) + int(float(walks7))) / (int(float(atbats7)) + int(float(walks7)))
    formatobp7 = str(obp7)
    OBP7 = formatobp7[2:5]
    #print (OBP7)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[6, 'Obp'] = OBP7
    df.to_csv("manitees.csv", index=False)
def manitees8obp():
    global obp8
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
            if index == 8:
                walks8 =(row[4])
    #print (hits8)
    #print (atbats8)
    #print (walks8)
    obp8 = (int(float(hits8)) + int(float(walks8))) / (int(float(atbats8)) + int(float(walks8)))
    formatobp8 = str(obp8)
    OBP8 = formatobp8[2:5]
    #print (OBP8)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[7, 'Obp'] = OBP8
    df.to_csv("manitees.csv", index=False)
def manitees9obp():
    global obp9
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
            if index == 9:
                walks9 =(row[4])
    #print (hits9)
    #print (atbats9)
    #print (walks9)
    obp9 = (int(float(hits9)) + int(float(walks9))) / (int(float(atbats9)) + int(float(walks9)))
    formatobp9 = str(obp9)
    OBP9 = formatobp9[2:5]
    #print (OBP9)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[8, 'Obp'] = OBP9
    df.to_csv("manitees.csv", index=False)
def manitees1slg():
    global slg1
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                singles1 =(row[5])
            if index == 1:
                doubles1 =(row[6])
            if index == 1:
                triples1 =(row[7])
            if index == 1:
                hrs1 =(row[3])
            if index == 1:
                atbats1 =(row[2])
    #print (singles1)
    #print (doubles1)
    #print (triples1)
    #print (hrs1)
    #print (atbats1)
    slg1 = ((int(float(singles1))) + (int(float(doubles1))*2) + (int(float(triples1))*3) + (int(float(hrs1))*4)) / int(float(atbats1))
    formatobp1 = str(slg1)
    SLG1 = formatobp1[2:5]
    #print (SLG1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[0, 'Slg'] = SLG1
    df.to_csv("manitees.csv", index=False)
def manitees2slg():
    global slg2
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                singles2 =(row[5])
            if index == 2:
                doubles2 =(row[6])
            if index == 2:
                triples2 =(row[7])
            if index == 2:
                hrs2 =(row[3])
            if index == 2:
                atbats2 =(row[2])
    #print (singles2)
    #print (doubles2)
    #print (triples2)
    #print (hrs2)
    #print (atbats2)
    slg2 = ((int(float(singles2))) + (int(float(doubles2))*2) + (int(float(triples2))*3) + (int(float(hrs2))*4)) / int(float(atbats2))
    formatobp2 = str(slg2)
    SLG2 = formatobp2[2:5]
    #print (SLG2)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[1, 'Slg'] = SLG2
    df.to_csv("manitees.csv", index=False)
def manitees3slg():
    global slg3
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                singles3 =(row[5])
            if index == 3:
                doubles3 =(row[6])
            if index == 3:
                triples3 =(row[7])
            if index == 3:
                hrs3 =(row[3])
            if index == 3:
                atbats3 =(row[2])
    #print (singles3)
    #print (doubles3)
    #print (triples3)
    #print (hrs3)
    #print (atbats3)
    slg3 = ((int(float(singles3))) + (int(float(doubles3))*2) + (int(float(triples3))*3) + (int(float(hrs3))*4)) / int(float(atbats3))
    formatobp3 = str(slg3)
    SLG3 = formatobp3[2:5]
    #print (SLG3)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[2, 'Slg'] = SLG3
    df.to_csv("manitees.csv", index=False)
def manitees4slg():
    global slg4
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                singles4 =(row[5])
            if index == 4:
                doubles4 =(row[6])
            if index == 4:
                triples4 =(row[7])
            if index == 4:
                hrs4 =(row[3])
            if index == 4:
                atbats4 =(row[2])
    #print (singles4)
    #print (doubles4)
    #print (triples4)
    #print (hrs4)
    #print (atbats4)
    slg4 = ((int(float(singles4))) + (int(float(doubles4))*2) + (int(float(triples4))*3) + (int(float(hrs4))*4)) / int(float(atbats4))
    formatobp4 = str(slg4)
    SLG4 = formatobp4[2:5]
    #print (SLG4)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[3, 'Slg'] = SLG4
    df.to_csv("manitees.csv", index=False)
def manitees5slg():
    global slg5
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                singles5 =(row[5])
            if index == 5:
                doubles5 =(row[6])
            if index == 5:
                triples5 =(row[7])
            if index == 5:
                hrs5 =(row[3])
            if index == 5:
                atbats5 =(row[2])
    #print (singles5)
    #print (doubles5)
    #print (triples5)
    #print (hrs5)
    #print (atbats5)
    slg5 = ((int(float(singles5))) + (int(float(doubles5))*2) + (int(float(triples5))*3) + (int(float(hrs5))*4)) / int(float(atbats5))
    formatobp5 = str(slg5)
    SLG5 = formatobp5[2:5]
    #print (SLG5)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[4, 'Slg'] = SLG5
    df.to_csv("manitees.csv", index=False)
def manitees6slg():
    global slg6
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                singles6 =(row[5])
            if index == 6:
                doubles6 =(row[6])
            if index == 6:
                triples6 =(row[7])
            if index == 6:
                hrs6 =(row[3])
            if index == 6:
                atbats6 =(row[2])
    #print (singles6)
    #print (doubles6)
    #print (triples6)
    #print (hrs6)
    #print (atbats6)
    slg6 = ((int(float(singles6))) + (int(float(doubles6))*2) + (int(float(triples6))*3) + (int(float(hrs6))*4)) / int(float(atbats6))
    formatobp6 = str(slg6)
    SLG6 = formatobp6[2:5]
    #print (SLG6)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[5, 'Slg'] = SLG6
    df.to_csv("manitees.csv", index=False)
def manitees7slg():
    global slg7
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                singles7 =(row[5])
            if index == 7:
                doubles7 =(row[6])
            if index == 7:
                triples7 =(row[7])
            if index == 7:
                hrs7 =(row[3])
            if index == 7:
                atbats7 =(row[2])
    #print (singles7)
    #print (doubles7)
    #print (triples7)
    #print (hrs7)
    #print (atbats7)
    slg7 = ((int(float(singles7))) + (int(float(doubles7))*2) + (int(float(triples7))*3) + (int(float(hrs7))*4)) / int(float(atbats7))
    formatobp7 = str(slg7)
    SLG7 = formatobp7[2:5]
    #print (SLG7)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[6, 'Slg'] = SLG7
    df.to_csv("manitees.csv", index=False)
def manitees8slg():
    global slg8
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                singles8 =(row[5])
            if index == 8:
                doubles8 =(row[6])
            if index == 8:
                triples8 =(row[7])
            if index == 8:
                hrs8 =(row[3])
            if index == 8:
                atbats8 =(row[2])
    #print (singles8)
    #print (doubles8)
    #print (triples8)
    #print (hrs8)
    #print (atbats8)
    slg8 = ((int(float(singles8))) + (int(float(doubles8))*2) + (int(float(triples8))*3) + (int(float(hrs8))*4)) / int(float(atbats8))
    formatobp8 = str(slg8)
    SLG8 = formatobp8[2:5]
    #print (SLG8)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[7, 'Slg'] = SLG8
    df.to_csv("manitees.csv", index=False)
def manitees9slg():
    global slg9
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                singles9 =(row[5])
            if index == 9:
                doubles9 =(row[6])
            if index == 9:
                triples9 =(row[7])
            if index == 9:
                hrs9 =(row[3])
            if index == 9:
                atbats9 =(row[2])
    #print (singles9)
    #print (doubles9)
    #print (triples9)
    #print (hrs9)
    #print (atbats9)
    slg9 = ((int(float(singles9))) + (int(float(doubles9))*2) + (int(float(triples9))*3) + (int(float(hrs9))*4)) / int(float(atbats9))
    formatobp9 = str(slg9)
    SLG9 = formatobp9[2:5]
    #print (SLG9)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[8, 'Slg'] = SLG9
    df.to_csv("manitees.csv", index=False)
def manitees1ops():
    ops1 = obp1 + slg1
    formatops1 = str(ops1)
    OPS1 = formatops1[0:5]
    #print (OPS1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[0, 'Ops'] = float(OPS1)
    df.to_csv("manitees.csv", index=False)
def manitees2ops():
    ops2 = obp2 + slg2
    formatops2 = str(ops2)
    OPS2 = formatops2[0:5]
    #print (OPS2)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[1, 'Ops'] = float(OPS2)
    df.to_csv("manitees.csv", index=False)
def manitees3ops():
    ops3 = obp3 + slg3
    formatops3 = str(ops3)
    OPS3 = formatops3[0:5]
    #print (OPS3)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[2, 'Ops'] = float(OPS3)
    df.to_csv("manitees.csv", index=False)
def manitees4ops():
    ops4 = obp4 + slg4
    formatops4 = str(ops4)
    OPS4 = formatops4[0:5]
    #print (OPS4)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[3, 'Ops'] = float(OPS4)
    df.to_csv("manitees.csv", index=False)
def manitees5ops():
    ops5 = obp5 + slg5
    formatops5 = str(ops5)
    OPS5 = formatops5[0:5]
    #print (OPS5)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[4, 'Ops'] = float(OPS5)
    df.to_csv("manitees.csv", index=False)
def manitees6ops():
    ops6 = obp6 + slg6
    formatops6 = str(ops6)
    OPS6 = formatops6[0:5]
    #print (OPS6)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[5, 'Ops'] = float(OPS6)
    df.to_csv("manitees.csv", index=False)
def manitees7ops():
    ops7 = obp7 + slg7
    formatops7 = str(ops7)
    OPS7 = formatops7[0:5]
    #print (OPS7)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[6, 'Ops'] = float(OPS7)
    df.to_csv("manitees.csv", index=False)
def manitees8ops():
    ops8 = obp8 + slg8
    formatops8 = str(ops8)
    OPS8 = formatops8[0:5]
    #print (OPS8)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[7, 'Ops'] = float(OPS8)
    df.to_csv("manitees.csv", index=False)
def manitees9ops():
    ops9 = obp9 + slg9
    formatops9 = str(ops9)
    OPS9 = formatops9[0:5]
    #print (OPS9)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[8, 'Ops'] = float(OPS9)
    df.to_csv("manitees.csv", index=False)
def cheesestakes1baa():
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
    #print (hits1)
    #print (atbats1)
    baa1 = int(float(hits1)) / int(float(atbats1))
    formatbaa1 = str(baa1)
    avg1 = formatbaa1[2:5]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[0, 'Ba'] = avg1
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes2baa():
    import csv
    with open('cheesestakes.csv') as test2:
        csv_reader = csv.reader(test2)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
    #print (hits2)
    #print (atbats2)
    baa2 = int(float(hits2)) / int(float(atbats2))
    formatbaa2 = str(baa2)
    avg2 = formatbaa2[2:5]
    #print (avg2)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[1, 'Ba'] = avg2
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes3baa():
    import csv
    with open('cheesestakes.csv') as test3:
        csv_reader = csv.reader(test3)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
    #print (hits3)
    #print (atbats3)
    baa3 = int(float(hits3)) / int(float(atbats3))
    formatbaa3 = str(baa3)
    avg3 = formatbaa3[2:5]
    #print (avg3)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[2, 'Ba'] = avg3
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes4baa():
    import csv
    with open('cheesestakes.csv') as test4:
        csv_reader = csv.reader(test4)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
    #print (hits4)
    #print (atbats4)
    baa4 = int(float(hits4)) / int(float(atbats4))
    formatbaa4 = str(baa4)
    avg4 = formatbaa4[2:5]
    #print (avg4)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[3, 'Ba'] = avg4
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes5baa():
    import csv
    with open('cheesestakes.csv') as test5:
        csv_reader = csv.reader(test5)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
    #print (hits5)
    #print (atbats5)
    baa5 = int(float(hits5)) / int(float(atbats5))
    formatbaa5 = str(baa5)
    avg5 = formatbaa5[2:5]
    #print (avg5)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[4, 'Ba'] = avg5
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes6baa():
    import csv
    with open('cheesestakes.csv') as test6:
        csv_reader = csv.reader(test6)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
    #print (hits6)
    #print (atbats6)
    baa6 = int(float(hits6)) / int(float(atbats6))
    formatbaa6 = str(baa6)
    avg6 = formatbaa6[2:5]
    #print (avg6)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[5, 'Ba'] = avg6
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes7baa():
    import csv
    with open('cheesestakes.csv') as test7:
        csv_reader = csv.reader(test7)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
    #print (hits7)
    #print (atbats7)
    baa7 = int(float(hits7)) / int(float(atbats7))
    formatbaa7 = str(baa7)
    avg7 = formatbaa7[2:5]
    #print (avg7)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[6, 'Ba'] = avg7
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes8baa():
    import csv
    with open('cheesestakes.csv') as test8:
        csv_reader = csv.reader(test8)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
    #print (hits8)
    #print (atbats8)
    baa8 = int(float(hits8)) / int(float(atbats8))
    formatbaa8 = str(baa8)
    avg8 = formatbaa8[2:5]
    #print (avg8)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[7, 'Ba'] = avg8
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes9baa():
    import csv
    with open('cheesestakes.csv') as test9:
        csv_reader = csv.reader(test9)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
    #print (hits9)
    #print (atbats9)
    baa9 = int(float(hits9)) / int(float(atbats9))
    formatbaa9 = str(baa9)
    avg9 = formatbaa9[2:5]
    #print (avg9)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[8, 'Ba'] = avg9
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes1obp():
    global obp1
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
            if index == 1:
                walks1 =(row[4])
    #print (hits1)
    #print (atbats1)
    #print (walks1)
    obp1 = (int(float(hits1)) + int(float(walks1))) / (int(float(atbats1)) + int(float(walks1)))
    formatobp1 = str(obp1)
    OBP1 = formatobp1[2:5]
    #print (OBP1)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[0, 'Obp'] = OBP1
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes2obp():
    global obp2
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
            if index == 2:
                walks2 =(row[4])
    #print (hits2)
    #print (atbats2)
    #print (walks2)
    obp2 = (int(float(hits2)) + int(float(walks2))) / (int(float(atbats2)) + int(float(walks2)))
    formatobp2 = str(obp2)
    OBP2 = formatobp2[2:5]
    #print (OBP2)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[1, 'Obp'] = OBP2
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes3obp():
    global obp3
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
            if index == 3:
                walks3 =(row[4])
    #print (hits3)
    #print (atbats3)
    #print (walks3)
    obp3 = (int(float(hits3)) + int(float(walks3))) / (int(float(atbats3)) + int(float(walks3)))
    formatobp3 = str(obp3)
    OBP3 = formatobp3[2:5]
    #print (OBP3)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[2, 'Obp'] = OBP3
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes4obp():
    global obp4
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
            if index == 4:
                walks4 =(row[4])
    #print (hits4)
    #print (atbats4)
    #print (walks4)
    obp4 = (int(float(hits4)) + int(float(walks4))) / (int(float(atbats4)) + int(float(walks4)))
    formatobp4 = str(obp4)
    OBP4 = formatobp4[2:5]
    #print (OBP4)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[3, 'Obp'] = OBP4
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes5obp():
    global obp5
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
            if index == 5:
                walks5 =(row[4])
    #print (hits5)
    #print (atbats5)
    #print (walks5)
    obp5 = (int(float(hits5)) + int(float(walks5))) / (int(float(atbats5)) + int(float(walks5)))
    formatobp5 = str(obp5)
    OBP5 = formatobp5[2:5]
    #print (OBP5)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[4, 'Obp'] = OBP5
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes6obp():
    global obp6
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
            if index == 6:
                walks6 =(row[4])
    #print (hits6)
    #print (atbats6)
    #print (walks6)
    obp6 = (int(float(hits6)) + int(float(walks6))) / (int(float(atbats6)) + int(float(walks6)))
    formatobp6 = str(obp6)
    OBP6 = formatobp6[2:5]
    #print (OBP6)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[5, 'Obp'] = OBP6
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes7obp():
    global obp7
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
            if index == 7:
                walks7 =(row[4])
    #print (hits7)
    #print (atbats7)
    #print (walks7)
    obp7 = (int(float(hits7)) + int(float(walks7))) / (int(float(atbats7)) + int(float(walks7)))
    formatobp7 = str(obp7)
    OBP7 = formatobp7[2:5]
    #print (OBP7)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[6, 'Obp'] = OBP7
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes8obp():
    global obp8
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
            if index == 8:
                walks8 =(row[4])
    #print (hits8)
    #print (atbats8)
    #print (walks8)
    obp8 = (int(float(hits8)) + int(float(walks8))) / (int(float(atbats8)) + int(float(walks8)))
    formatobp8 = str(obp8)
    OBP8 = formatobp8[2:5]
    #print (OBP8)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[7, 'Obp'] = OBP8
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes9obp():
    global obp9
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
            if index == 9:
                walks9 =(row[4])
    #print (hits9)
    #print (atbats9)
    #print (walks9)
    obp9 = (int(float(hits9)) + int(float(walks9))) / (int(float(atbats9)) + int(float(walks9)))
    formatobp9 = str(obp9)
    OBP9 = formatobp9[2:5]
    #print (OBP9)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[8, 'Obp'] = OBP9
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes1slg():
    global slg1
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                singles1 =(row[5])
            if index == 1:
                doubles1 =(row[6])
            if index == 1:
                triples1 =(row[7])
            if index == 1:
                hrs1 =(row[3])
            if index == 1:
                atbats1 =(row[2])
    #print (singles1)
    #print (doubles1)
    #print (triples1)
    #print (hrs1)
    #print (atbats1)
    slg1 = ((int(float(singles1))) + (int(float(doubles1))*2) + (int(float(triples1))*3) + (int(float(hrs1))*4)) / int(float(atbats1))
    formatobp1 = str(slg1)
    SLG1 = formatobp1[2:5]
    #print (SLG1)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[0, 'Slg'] = SLG1
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes2slg():
    global slg2
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                singles2 =(row[5])
            if index == 2:
                doubles2 =(row[6])
            if index == 2:
                triples2 =(row[7])
            if index == 2:
                hrs2 =(row[3])
            if index == 2:
                atbats2 =(row[2])
    #print (singles2)
    #print (doubles2)
    #print (triples2)
    #print (hrs2)
    #print (atbats2)
    slg2 = ((int(float(singles2))) + (int(float(doubles2))*2) + (int(float(triples2))*3) + (int(float(hrs2))*4)) / int(float(atbats2))
    formatobp2 = str(slg2)
    SLG2 = formatobp2[2:5]
    #print (SLG2)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[1, 'Slg'] = SLG2
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes3slg():
    global slg3
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                singles3 =(row[5])
            if index == 3:
                doubles3 =(row[6])
            if index == 3:
                triples3 =(row[7])
            if index == 3:
                hrs3 =(row[3])
            if index == 3:
                atbats3 =(row[2])
    #print (singles3)
    #print (doubles3)
    #print (triples3)
    #print (hrs3)
    #print (atbats3)
    slg3 = ((int(float(singles3))) + (int(float(doubles3))*2) + (int(float(triples3))*3) + (int(float(hrs3))*4)) / int(float(atbats3))
    formatobp3 = str(slg3)
    SLG3 = formatobp3[2:5]
    #print (SLG3)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[2, 'Slg'] = SLG3
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes4slg():
    global slg4
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                singles4 =(row[5])
            if index == 4:
                doubles4 =(row[6])
            if index == 4:
                triples4 =(row[7])
            if index == 4:
                hrs4 =(row[3])
            if index == 4:
                atbats4 =(row[2])
    #print (singles4)
    #print (doubles4)
    #print (triples4)
    #print (hrs4)
    #print (atbats4)
    slg4 = ((int(float(singles4))) + (int(float(doubles4))*2) + (int(float(triples4))*3) + (int(float(hrs4))*4)) / int(float(atbats4))
    formatobp4 = str(slg4)
    SLG4 = formatobp4[2:5]
    #print (SLG4)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[3, 'Slg'] = SLG4
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes5slg():
    global slg5
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                singles5 =(row[5])
            if index == 5:
                doubles5 =(row[6])
            if index == 5:
                triples5 =(row[7])
            if index == 5:
                hrs5 =(row[3])
            if index == 5:
                atbats5 =(row[2])
    #print (singles5)
    #print (doubles5)
    #print (triples5)
    #print (hrs5)
    #print (atbats5)
    slg5 = ((int(float(singles5))) + (int(float(doubles5))*2) + (int(float(triples5))*3) + (int(float(hrs5))*4)) / int(float(atbats5))
    formatobp5 = str(slg5)
    SLG5 = formatobp5[2:5]
    #print (SLG5)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[4, 'Slg'] = SLG5
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes6slg():
    global slg6
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                singles6 =(row[5])
            if index == 6:
                doubles6 =(row[6])
            if index == 6:
                triples6 =(row[7])
            if index == 6:
                hrs6 =(row[3])
            if index == 6:
                atbats6 =(row[2])
    #print (singles6)
    #print (doubles6)
    #print (triples6)
    #print (hrs6)
    #print (atbats6)
    slg6 = ((int(float(singles6))) + (int(float(doubles6))*2) + (int(float(triples6))*3) + (int(float(hrs6))*4)) / int(float(atbats6))
    formatobp6 = str(slg6)
    SLG6 = formatobp6[2:5]
    #print (SLG6)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[5, 'Slg'] = SLG6
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes7slg():
    global slg7
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                singles7 =(row[5])
            if index == 7:
                doubles7 =(row[6])
            if index == 7:
                triples7 =(row[7])
            if index == 7:
                hrs7 =(row[3])
            if index == 7:
                atbats7 =(row[2])
    #print (singles7)
    #print (doubles7)
    #print (triples7)
    #print (hrs7)
    #print (atbats7)
    slg7 = ((int(float(singles7))) + (int(float(doubles7))*2) + (int(float(triples7))*3) + (int(float(hrs7))*4)) / int(float(atbats7))
    formatobp7 = str(slg7)
    SLG7 = formatobp7[2:5]
    #print (SLG7)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[6, 'Slg'] = SLG7
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes8slg():
    global slg8
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                singles8 =(row[5])
            if index == 8:
                doubles8 =(row[6])
            if index == 8:
                triples8 =(row[7])
            if index == 8:
                hrs8 =(row[3])
            if index == 8:
                atbats8 =(row[2])
    #print (singles8)
    #print (doubles8)
    #print (triples8)
    #print (hrs8)
    #print (atbats8)
    slg8 = ((int(float(singles8))) + (int(float(doubles8))*2) + (int(float(triples8))*3) + (int(float(hrs8))*4)) / int(float(atbats8))
    formatobp8 = str(slg8)
    SLG8 = formatobp8[2:5]
    #print (SLG8)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[7, 'Slg'] = SLG8
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes9slg():
    global slg9
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                singles9 =(row[5])
            if index == 9:
                doubles9 =(row[6])
            if index == 9:
                triples9 =(row[7])
            if index == 9:
                hrs9 =(row[3])
            if index == 9:
                atbats9 =(row[2])
    #print (singles9)
    #print (doubles9)
    #print (triples9)
    #print (hrs9)
    #print (atbats9)
    slg9 = ((int(float(singles9))) + (int(float(doubles9))*2) + (int(float(triples9))*3) + (int(float(hrs9))*4)) / int(float(atbats9))
    formatobp9 = str(slg9)
    SLG9 = formatobp9[2:5]
    #print (SLG9)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[8, 'Slg'] = SLG9
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes1ops():
    ops1 = obp1 + slg1
    formatops1 = str(ops1)
    OPS1 = formatops1[0:5]
    #print (OPS1)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[0, 'Ops'] = float(OPS1)
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes2ops():
    ops2 = obp2 + slg2
    formatops2 = str(ops2)
    OPS2 = formatops2[0:5]
    #print (OPS2)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[1, 'Ops'] = float(OPS2)
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes3ops():
    ops3 = obp3 + slg3
    formatops3 = str(ops3)
    OPS3 = formatops3[0:5]
    #print (OPS3)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[2, 'Ops'] = float(OPS3)
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes4ops():
    ops4 = obp4 + slg4
    formatops4 = str(ops4)
    OPS4 = formatops4[0:5]
    #print (OPS4)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[3, 'Ops'] = float(OPS4)
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes5ops():
    ops5 = obp5 + slg5
    formatops5 = str(ops5)
    OPS5 = formatops5[0:5]
    #print (OPS5)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[4, 'Ops'] = float(OPS5)
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes6ops():
    ops6 = obp6 + slg6
    formatops6 = str(ops6)
    OPS6 = formatops6[0:5]
    #print (OPS6)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[5, 'Ops'] = float(OPS6)
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes7ops():
    ops7 = obp7 + slg7
    formatops7 = str(ops7)
    OPS7 = formatops7[0:5]
    #print (OPS7)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[6, 'Ops'] = float(OPS7)
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes8ops():
    ops8 = obp8 + slg8
    formatops8 = str(ops8)
    OPS8 = formatops8[0:5]
    #print (OPS8)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[7, 'Ops'] = float(OPS8)
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes9ops():
    ops9 = obp9 + slg9
    formatops9 = str(ops9)
    OPS9 = formatops9[0:5]
    #print (OPS9)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[8, 'Ops'] = float(OPS9)
    df.to_csv("cheesestakes.csv", index=False)
def blondes1baa():
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
    #print (hits1)
    #print (atbats1)
    baa1 = int(float(hits1)) / int(float(atbats1))
    formatbaa1 = str(baa1)
    avg1 = formatbaa1[2:5]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[0, 'Ba'] = avg1
    df.to_csv("blondes.csv", index=False)
def blondes2baa():
    import csv
    with open('blondes.csv') as test2:
        csv_reader = csv.reader(test2)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
    #print (hits2)
    #print (atbats2)
    baa2 = int(float(hits2)) / int(float(atbats2))
    formatbaa2 = str(baa2)
    avg2 = formatbaa2[2:5]
    #print (avg2)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[1, 'Ba'] = avg2
    df.to_csv("blondes.csv", index=False)
def blondes3baa():
    import csv
    with open('blondes.csv') as test3:
        csv_reader = csv.reader(test3)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
    #print (hits3)
    #print (atbats3)
    baa3 = int(float(hits3)) / int(float(atbats3))
    formatbaa3 = str(baa3)
    avg3 = formatbaa3[2:5]
    #print (avg3)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[2, 'Ba'] = avg3
    df.to_csv("blondes.csv", index=False)
def blondes4baa():
    import csv
    with open('blondes.csv') as test4:
        csv_reader = csv.reader(test4)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
    #print (hits4)
    #print (atbats4)
    baa4 = int(float(hits4)) / int(float(atbats4))
    formatbaa4 = str(baa4)
    avg4 = formatbaa4[2:5]
    #print (avg4)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[3, 'Ba'] = avg4
    df.to_csv("blondes.csv", index=False)
def blondes5baa():
    import csv
    with open('blondes.csv') as test5:
        csv_reader = csv.reader(test5)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
    #print (hits5)
    #print (atbats5)
    baa5 = int(float(hits5)) / int(float(atbats5))
    formatbaa5 = str(baa5)
    avg5 = formatbaa5[2:5]
    #print (avg5)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[4, 'Ba'] = avg5
    df.to_csv("blondes.csv", index=False)
def blondes6baa():
    import csv
    with open('blondes.csv') as test6:
        csv_reader = csv.reader(test6)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
    #print (hits6)
    #print (atbats6)
    baa6 = int(float(hits6)) / int(float(atbats6))
    formatbaa6 = str(baa6)
    avg6 = formatbaa6[2:5]
    #print (avg6)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[5, 'Ba'] = avg6
    df.to_csv("blondes.csv", index=False)
def blondes7baa():
    import csv
    with open('blondes.csv') as test7:
        csv_reader = csv.reader(test7)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
    #print (hits7)
    #print (atbats7)
    baa7 = int(float(hits7)) / int(float(atbats7))
    formatbaa7 = str(baa7)
    avg7 = formatbaa7[2:5]
    #print (avg7)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[6, 'Ba'] = avg7
    df.to_csv("blondes.csv", index=False)
def blondes8baa():
    import csv
    with open('blondes.csv') as test8:
        csv_reader = csv.reader(test8)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
    #print (hits8)
    #print (atbats8)
    baa8 = int(float(hits8)) / int(float(atbats8))
    formatbaa8 = str(baa8)
    avg8 = formatbaa8[2:5]
    #print (avg8)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[7, 'Ba'] = avg8
    df.to_csv("blondes.csv", index=False)
def blondes9baa():
    import csv
    with open('blondes.csv') as test9:
        csv_reader = csv.reader(test9)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
    #print (hits9)
    #print (atbats9)
    baa9 = int(float(hits9)) / int(float(atbats9))
    formatbaa9 = str(baa9)
    avg9 = formatbaa9[2:5]
    #print (avg9)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[8, 'Ba'] = avg9
    df.to_csv("blondes.csv", index=False)
def blondes1obp():
    global obp1
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
            if index == 1:
                walks1 =(row[4])
    #print (hits1)
    #print (atbats1)
    #print (walks1)
    obp1 = (int(float(hits1)) + int(float(walks1))) / (int(float(atbats1)) + int(float(walks1)))
    formatobp1 = str(obp1)
    OBP1 = formatobp1[2:5]
    #print (OBP1)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[0, 'Obp'] = OBP1
    df.to_csv("blondes.csv", index=False)
def blondes2obp():
    global obp2
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
            if index == 2:
                walks2 =(row[4])
    #print (hits2)
    #print (atbats2)
    #print (walks2)
    obp2 = (int(float(hits2)) + int(float(walks2))) / (int(float(atbats2)) + int(float(walks2)))
    formatobp2 = str(obp2)
    OBP2 = formatobp2[2:5]
    #print (OBP2)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[1, 'Obp'] = OBP2
    df.to_csv("blondes.csv", index=False)
def blondes3obp():
    global obp3
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
            if index == 3:
                walks3 =(row[4])
    #print (hits3)
    #print (atbats3)
    #print (walks3)
    obp3 = (int(float(hits3)) + int(float(walks3))) / (int(float(atbats3)) + int(float(walks3)))
    formatobp3 = str(obp3)
    OBP3 = formatobp3[2:5]
    #print (OBP3)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[2, 'Obp'] = OBP3
    df.to_csv("blondes.csv", index=False)
def blondes4obp():
    global obp4
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
            if index == 4:
                walks4 =(row[4])
    #print (hits4)
    #print (atbats4)
    #print (walks4)
    obp4 = (int(float(hits4)) + int(float(walks4))) / (int(float(atbats4)) + int(float(walks4)))
    formatobp4 = str(obp4)
    OBP4 = formatobp4[2:5]
    #print (OBP4)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[3, 'Obp'] = OBP4
    df.to_csv("blondes.csv", index=False)
def blondes5obp():
    global obp5
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
            if index == 5:
                walks5 =(row[4])
    #print (hits5)
    #print (atbats5)
    #print (walks5)
    obp5 = (int(float(hits5)) + int(float(walks5))) / (int(float(atbats5)) + int(float(walks5)))
    formatobp5 = str(obp5)
    OBP5 = formatobp5[2:5]
    #print (OBP5)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[4, 'Obp'] = OBP5
    df.to_csv("blondes.csv", index=False)
def blondes6obp():
    global obp6
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
            if index == 6:
                walks6 =(row[4])
    #print (hits6)
    #print (atbats6)
    #print (walks6)
    obp6 = (int(float(hits6)) + int(float(walks6))) / (int(float(atbats6)) + int(float(walks6)))
    formatobp6 = str(obp6)
    OBP6 = formatobp6[2:5]
    #print (OBP6)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[5, 'Obp'] = OBP6
    df.to_csv("blondes.csv", index=False)
def blondes7obp():
    global obp7
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
            if index == 7:
                walks7 =(row[4])
    #print (hits7)
    #print (atbats7)
    #print (walks7)
    obp7 = (int(float(hits7)) + int(float(walks7))) / (int(float(atbats7)) + int(float(walks7)))
    formatobp7 = str(obp7)
    OBP7 = formatobp7[2:5]
    #print (OBP7)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[6, 'Obp'] = OBP7
    df.to_csv("blondes.csv", index=False)
def blondes8obp():
    global obp8
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
            if index == 8:
                walks8 =(row[4])
    #print (hits8)
    #print (atbats8)
    #print (walks8)
    obp8 = (int(float(hits8)) + int(float(walks8))) / (int(float(atbats8)) + int(float(walks8)))
    formatobp8 = str(obp8)
    OBP8 = formatobp8[2:5]
    #print (OBP8)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[7, 'Obp'] = OBP8
    df.to_csv("blondes.csv", index=False)
def blondes9obp():
    global obp9
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
            if index == 9:
                walks9 =(row[4])
    #print (hits9)
    #print (atbats9)
    #print (walks9)
    obp9 = (int(float(hits9)) + int(float(walks9))) / (int(float(atbats9)) + int(float(walks9)))
    formatobp9 = str(obp9)
    OBP9 = formatobp9[2:5]
    #print (OBP9)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[8, 'Obp'] = OBP9
    df.to_csv("blondes.csv", index=False)
def blondes1slg():
    global slg1
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                singles1 =(row[5])
            if index == 1:
                doubles1 =(row[6])
            if index == 1:
                triples1 =(row[7])
            if index == 1:
                hrs1 =(row[3])
            if index == 1:
                atbats1 =(row[2])
    #print (singles1)
    #print (doubles1)
    #print (triples1)
    #print (hrs1)
    #print (atbats1)
    slg1 = ((int(float(singles1))) + (int(float(doubles1))*2) + (int(float(triples1))*3) + (int(float(hrs1))*4)) / int(float(atbats1))
    formatobp1 = str(slg1)
    SLG1 = formatobp1[2:5]
    #print (SLG1)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[0, 'Slg'] = SLG1
    df.to_csv("blondes.csv", index=False)
def blondes2slg():
    global slg2
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                singles2 =(row[5])
            if index == 2:
                doubles2 =(row[6])
            if index == 2:
                triples2 =(row[7])
            if index == 2:
                hrs2 =(row[3])
            if index == 2:
                atbats2 =(row[2])
    #print (singles2)
    #print (doubles2)
    #print (triples2)
    #print (hrs2)
    #print (atbats2)
    slg2 = ((int(float(singles2))) + (int(float(doubles2))*2) + (int(float(triples2))*3) + (int(float(hrs2))*4)) / int(float(atbats2))
    formatobp2 = str(slg2)
    SLG2 = formatobp2[2:5]
    #print (SLG2)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[1, 'Slg'] = SLG2
    df.to_csv("blondes.csv", index=False)
def blondes3slg():
    global slg3
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                singles3 =(row[5])
            if index == 3:
                doubles3 =(row[6])
            if index == 3:
                triples3 =(row[7])
            if index == 3:
                hrs3 =(row[3])
            if index == 3:
                atbats3 =(row[2])
    #print (singles3)
    #print (doubles3)
    #print (triples3)
    #print (hrs3)
    #print (atbats3)
    slg3 = ((int(float(singles3))) + (int(float(doubles3))*2) + (int(float(triples3))*3) + (int(float(hrs3))*4)) / int(float(atbats3))
    formatobp3 = str(slg3)
    SLG3 = formatobp3[2:5]
    #print (SLG3)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[2, 'Slg'] = SLG3
    df.to_csv("blondes.csv", index=False)
def blondes4slg():
    global slg4
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                singles4 =(row[5])
            if index == 4:
                doubles4 =(row[6])
            if index == 4:
                triples4 =(row[7])
            if index == 4:
                hrs4 =(row[3])
            if index == 4:
                atbats4 =(row[2])
    #print (singles4)
    #print (doubles4)
    #print (triples4)
    #print (hrs4)
    #print (atbats4)
    slg4 = ((int(float(singles4))) + (int(float(doubles4))*2) + (int(float(triples4))*3) + (int(float(hrs4))*4)) / int(float(atbats4))
    formatobp4 = str(slg4)
    SLG4 = formatobp4[2:5]
    #print (SLG4)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[3, 'Slg'] = SLG4
    df.to_csv("blondes.csv", index=False)
def blondes5slg():
    global slg5
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                singles5 =(row[5])
            if index == 5:
                doubles5 =(row[6])
            if index == 5:
                triples5 =(row[7])
            if index == 5:
                hrs5 =(row[3])
            if index == 5:
                atbats5 =(row[2])
    #print (singles5)
    #print (doubles5)
    #print (triples5)
    #print (hrs5)
    #print (atbats5)
    slg5 = ((int(float(singles5))) + (int(float(doubles5))*2) + (int(float(triples5))*3) + (int(float(hrs5))*4)) / int(float(atbats5))
    formatobp5 = str(slg5)
    SLG5 = formatobp5[2:5]
    #print (SLG5)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[4, 'Slg'] = SLG5
    df.to_csv("blondes.csv", index=False)
def blondes6slg():
    global slg6
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                singles6 =(row[5])
            if index == 6:
                doubles6 =(row[6])
            if index == 6:
                triples6 =(row[7])
            if index == 6:
                hrs6 =(row[3])
            if index == 6:
                atbats6 =(row[2])
    #print (singles6)
    #print (doubles6)
    #print (triples6)
    #print (hrs6)
    #print (atbats6)
    slg6 = ((int(float(singles6))) + (int(float(doubles6))*2) + (int(float(triples6))*3) + (int(float(hrs6))*4)) / int(float(atbats6))
    formatobp6 = str(slg6)
    SLG6 = formatobp6[2:5]
    #print (SLG6)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[5, 'Slg'] = SLG6
    df.to_csv("blondes.csv", index=False)
def blondes7slg():
    global slg7
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                singles7 =(row[5])
            if index == 7:
                doubles7 =(row[6])
            if index == 7:
                triples7 =(row[7])
            if index == 7:
                hrs7 =(row[3])
            if index == 7:
                atbats7 =(row[2])
    #print (singles7)
    #print (doubles7)
    #print (triples7)
    #print (hrs7)
    #print (atbats7)
    slg7 = ((int(float(singles7))) + (int(float(doubles7))*2) + (int(float(triples7))*3) + (int(float(hrs7))*4)) / int(float(atbats7))
    formatobp7 = str(slg7)
    SLG7 = formatobp7[2:5]
    #print (SLG7)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[6, 'Slg'] = SLG7
    df.to_csv("blondes.csv", index=False)
def blondes8slg():
    global slg8
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                singles8 =(row[5])
            if index == 8:
                doubles8 =(row[6])
            if index == 8:
                triples8 =(row[7])
            if index == 8:
                hrs8 =(row[3])
            if index == 8:
                atbats8 =(row[2])
    #print (singles8)
    #print (doubles8)
    #print (triples8)
    #print (hrs8)
    #print (atbats8)
    slg8 = ((int(float(singles8))) + (int(float(doubles8))*2) + (int(float(triples8))*3) + (int(float(hrs8))*4)) / int(float(atbats8))
    formatobp8 = str(slg8)
    SLG8 = formatobp8[2:5]
    #print (SLG8)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[7, 'Slg'] = SLG8
    df.to_csv("blondes.csv", index=False)
def blondes9slg():
    global slg9
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                singles9 =(row[5])
            if index == 9:
                doubles9 =(row[6])
            if index == 9:
                triples9 =(row[7])
            if index == 9:
                hrs9 =(row[3])
            if index == 9:
                atbats9 =(row[2])
    #print (singles9)
    #print (doubles9)
    #print (triples9)
    #print (hrs9)
    #print (atbats9)
    slg9 = ((int(float(singles9))) + (int(float(doubles9))*2) + (int(float(triples9))*3) + (int(float(hrs9))*4)) / int(float(atbats9))
    formatobp9 = str(slg9)
    SLG9 = formatobp9[2:5]
    #print (SLG9)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[8, 'Slg'] = SLG9
    df.to_csv("blondes.csv", index=False)
def blondes1ops():
    ops1 = obp1 + slg1
    formatops1 = str(ops1)
    OPS1 = formatops1[0:5]
    #print (OPS1)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[0, 'Ops'] = float(OPS1)
    df.to_csv("blondes.csv", index=False)
def blondes2ops():
    ops2 = obp2 + slg2
    formatops2 = str(ops2)
    OPS2 = formatops2[0:5]
    #print (OPS2)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[1, 'Ops'] = float(OPS2)
    df.to_csv("blondes.csv", index=False)
def blondes3ops():
    ops3 = obp3 + slg3
    formatops3 = str(ops3)
    OPS3 = formatops3[0:5]
    #print (OPS3)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[2, 'Ops'] = float(OPS3)
    df.to_csv("blondes.csv", index=False)
def blondes4ops():
    ops4 = obp4 + slg4
    formatops4 = str(ops4)
    OPS4 = formatops4[0:5]
    #print (OPS4)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[3, 'Ops'] = float(OPS4)
    df.to_csv("blondes.csv", index=False)
def blondes5ops():
    ops5 = obp5 + slg5
    formatops5 = str(ops5)
    OPS5 = formatops5[0:5]
    #print (OPS5)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[4, 'Ops'] = float(OPS5)
    df.to_csv("blondes.csv", index=False)
def blondes6ops():
    ops6 = obp6 + slg6
    formatops6 = str(ops6)
    OPS6 = formatops6[0:5]
    #print (OPS6)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[5, 'Ops'] = float(OPS6)
    df.to_csv("blondes.csv", index=False)
def blondes7ops():
    ops7 = obp7 + slg7
    formatops7 = str(ops7)
    OPS7 = formatops7[0:5]
    #print (OPS7)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[6, 'Ops'] = float(OPS7)
    df.to_csv("blondes.csv", index=False)
def blondes8ops():
    ops8 = obp8 + slg8
    formatops8 = str(ops8)
    OPS8 = formatops8[0:5]
    #print (OPS8)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[7, 'Ops'] = float(OPS8)
    df.to_csv("blondes.csv", index=False)
def blondes9ops():
    ops9 = obp9 + slg9
    formatops9 = str(ops9)
    OPS9 = formatops9[0:5]
    #print (OPS9)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[8, 'Ops'] = float(OPS9)
    df.to_csv("blondes.csv", index=False)
def sheet51baa():
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
    #print (hits1)
    #print (atbats1)
    baa1 = int(float(hits1)) / int(float(atbats1))
    formatbaa1 = str(baa1)
    avg1 = formatbaa1[2:5]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[0, 'Ba'] = avg1
    df.to_csv("sheet5.csv", index=False)
def sheet52baa():
    import csv
    with open('sheet5.csv') as test2:
        csv_reader = csv.reader(test2)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
    #print (hits2)
    #print (atbats2)
    baa2 = int(float(hits2)) / int(float(atbats2))
    formatbaa2 = str(baa2)
    avg2 = formatbaa2[2:5]
    #print (avg2)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[1, 'Ba'] = avg2
    df.to_csv("sheet5.csv", index=False)
def sheet53baa():
    import csv
    with open('sheet5.csv') as test3:
        csv_reader = csv.reader(test3)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
    #print (hits3)
    #print (atbats3)
    baa3 = int(float(hits3)) / int(float(atbats3))
    formatbaa3 = str(baa3)
    avg3 = formatbaa3[2:5]
    #print (avg3)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[2, 'Ba'] = avg3
    df.to_csv("sheet5.csv", index=False)
def sheet54baa():
    import csv
    with open('sheet5.csv') as test4:
        csv_reader = csv.reader(test4)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
    #print (hits4)
    #print (atbats4)
    baa4 = int(float(hits4)) / int(float(atbats4))
    formatbaa4 = str(baa4)
    avg4 = formatbaa4[2:5]
    #print (avg4)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[3, 'Ba'] = avg4
    df.to_csv("sheet5.csv", index=False)
def sheet55baa():
    import csv
    with open('sheet5.csv') as test5:
        csv_reader = csv.reader(test5)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
    #print (hits5)
    #print (atbats5)
    baa5 = int(float(hits5)) / int(float(atbats5))
    formatbaa5 = str(baa5)
    avg5 = formatbaa5[2:5]
    #print (avg5)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[4, 'Ba'] = avg5
    df.to_csv("sheet5.csv", index=False)
def sheet56baa():
    import csv
    with open('sheet5.csv') as test6:
        csv_reader = csv.reader(test6)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
    #print (hits6)
    #print (atbats6)
    baa6 = int(float(hits6)) / int(float(atbats6))
    formatbaa6 = str(baa6)
    avg6 = formatbaa6[2:5]
    #print (avg6)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[5, 'Ba'] = avg6
    df.to_csv("sheet5.csv", index=False)
def sheet57baa():
    import csv
    with open('sheet5.csv') as test7:
        csv_reader = csv.reader(test7)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
    #print (hits7)
    #print (atbats7)
    baa7 = int(float(hits7)) / int(float(atbats7))
    formatbaa7 = str(baa7)
    avg7 = formatbaa7[2:5]
    #print (avg7)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[6, 'Ba'] = avg7
    df.to_csv("sheet5.csv", index=False)
def sheet58baa():
    import csv
    with open('sheet5.csv') as test8:
        csv_reader = csv.reader(test8)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
    #print (hits8)
    #print (atbats8)
    baa8 = int(float(hits8)) / int(float(atbats8))
    formatbaa8 = str(baa8)
    avg8 = formatbaa8[2:5]
    #print (avg8)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[7, 'Ba'] = avg8
    df.to_csv("sheet5.csv", index=False)
def sheet59baa():
    import csv
    with open('sheet5.csv') as test9:
        csv_reader = csv.reader(test9)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
    #print (hits9)
    #print (atbats9)
    baa9 = int(float(hits9)) / int(float(atbats9))
    formatbaa9 = str(baa9)
    avg9 = formatbaa9[2:5]
    #print (avg9)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[8, 'Ba'] = avg9
    df.to_csv("sheet5.csv", index=False)
def sheet51obp():
    global obp1
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
            if index == 1:
                walks1 =(row[4])
    #print (hits1)
    #print (atbats1)
    #print (walks1)
    obp1 = (int(float(hits1)) + int(float(walks1))) / (int(float(atbats1)) + int(float(walks1)))
    formatobp1 = str(obp1)
    OBP1 = formatobp1[2:5]
    #print (OBP1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[0, 'Obp'] = OBP1
    df.to_csv("sheet5.csv", index=False)
def sheet52obp():
    global obp2
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
            if index == 2:
                walks2 =(row[4])
    #print (hits2)
    #print (atbats2)
    #print (walks2)
    obp2 = (int(float(hits2)) + int(float(walks2))) / (int(float(atbats2)) + int(float(walks2)))
    formatobp2 = str(obp2)
    OBP2 = formatobp2[2:5]
    #print (OBP2)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[1, 'Obp'] = OBP2
    df.to_csv("sheet5.csv", index=False)
def sheet53obp():
    global obp3
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
            if index == 3:
                walks3 =(row[4])
    #print (hits3)
    #print (atbats3)
    #print (walks3)
    obp3 = (int(float(hits3)) + int(float(walks3))) / (int(float(atbats3)) + int(float(walks3)))
    formatobp3 = str(obp3)
    OBP3 = formatobp3[2:5]
    #print (OBP3)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[2, 'Obp'] = OBP3
    df.to_csv("sheet5.csv", index=False)
def sheet54obp():
    global obp4
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
            if index == 4:
                walks4 =(row[4])
    #print (hits4)
    #print (atbats4)
    #print (walks4)
    obp4 = (int(float(hits4)) + int(float(walks4))) / (int(float(atbats4)) + int(float(walks4)))
    formatobp4 = str(obp4)
    OBP4 = formatobp4[2:5]
    #print (OBP4)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[3, 'Obp'] = OBP4
    df.to_csv("sheet5.csv", index=False)
def sheet55obp():
    global obp5
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
            if index == 5:
                walks5 =(row[4])
    #print (hits5)
    #print (atbats5)
    #print (walks5)
    obp5 = (int(float(hits5)) + int(float(walks5))) / (int(float(atbats5)) + int(float(walks5)))
    formatobp5 = str(obp5)
    OBP5 = formatobp5[2:5]
    #print (OBP5)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[4, 'Obp'] = OBP5
    df.to_csv("sheet5.csv", index=False)
def sheet56obp():
    global obp6
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
            if index == 6:
                walks6 =(row[4])
    #print (hits6)
    #print (atbats6)
    #print (walks6)
    obp6 = (int(float(hits6)) + int(float(walks6))) / (int(float(atbats6)) + int(float(walks6)))
    formatobp6 = str(obp6)
    OBP6 = formatobp6[2:5]
    #print (OBP6)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[5, 'Obp'] = OBP6
    df.to_csv("sheet5.csv", index=False)
def sheet57obp():
    global obp7
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
            if index == 7:
                walks7 =(row[4])
    #print (hits7)
    #print (atbats7)
    #print (walks7)
    obp7 = (int(float(hits7)) + int(float(walks7))) / (int(float(atbats7)) + int(float(walks7)))
    formatobp7 = str(obp7)
    OBP7 = formatobp7[2:5]
    #print (OBP7)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[6, 'Obp'] = OBP7
    df.to_csv("sheet5.csv", index=False)
def sheet58obp():
    global obp8
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
            if index == 8:
                walks8 =(row[4])
    #print (hits8)
    #print (atbats8)
    #print (walks8)
    obp8 = (int(float(hits8)) + int(float(walks8))) / (int(float(atbats8)) + int(float(walks8)))
    formatobp8 = str(obp8)
    OBP8 = formatobp8[2:5]
    #print (OBP8)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[7, 'Obp'] = OBP8
    df.to_csv("sheet5.csv", index=False)
def sheet59obp():
    global obp9
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
            if index == 9:
                walks9 =(row[4])
    #print (hits9)
    #print (atbats9)
    #print (walks9)
    obp9 = (int(float(hits9)) + int(float(walks9))) / (int(float(atbats9)) + int(float(walks9)))
    formatobp9 = str(obp9)
    OBP9 = formatobp9[2:5]
    #print (OBP9)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[8, 'Obp'] = OBP9
    df.to_csv("sheet5.csv", index=False)
def sheet51slg():
    global slg1
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                singles1 =(row[5])
            if index == 1:
                doubles1 =(row[6])
            if index == 1:
                triples1 =(row[7])
            if index == 1:
                hrs1 =(row[3])
            if index == 1:
                atbats1 =(row[2])
    #print (singles1)
    #print (doubles1)
    #print (triples1)
    #print (hrs1)
    #print (atbats1)
    slg1 = ((int(float(singles1))) + (int(float(doubles1))*2) + (int(float(triples1))*3) + (int(float(hrs1))*4)) / int(float(atbats1))
    formatobp1 = str(slg1)
    SLG1 = formatobp1[2:5]
    #print (SLG1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[0, 'Slg'] = SLG1
    df.to_csv("sheet5.csv", index=False)
def sheet52slg():
    global slg2
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                singles2 =(row[5])
            if index == 2:
                doubles2 =(row[6])
            if index == 2:
                triples2 =(row[7])
            if index == 2:
                hrs2 =(row[3])
            if index == 2:
                atbats2 =(row[2])
    #print (singles2)
    #print (doubles2)
    #print (triples2)
    #print (hrs2)
    #print (atbats2)
    slg2 = ((int(float(singles2))) + (int(float(doubles2))*2) + (int(float(triples2))*3) + (int(float(hrs2))*4)) / int(float(atbats2))
    formatobp2 = str(slg2)
    SLG2 = formatobp2[2:5]
    #print (SLG2)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[1, 'Slg'] = SLG2
    df.to_csv("sheet5.csv", index=False)
def sheet53slg():
    global slg3
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                singles3 =(row[5])
            if index == 3:
                doubles3 =(row[6])
            if index == 3:
                triples3 =(row[7])
            if index == 3:
                hrs3 =(row[3])
            if index == 3:
                atbats3 =(row[2])
    #print (singles3)
    #print (doubles3)
    #print (triples3)
    #print (hrs3)
    #print (atbats3)
    slg3 = ((int(float(singles3))) + (int(float(doubles3))*2) + (int(float(triples3))*3) + (int(float(hrs3))*4)) / int(float(atbats3))
    formatobp3 = str(slg3)
    SLG3 = formatobp3[2:5]
    #print (SLG3)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[2, 'Slg'] = SLG3
    df.to_csv("sheet5.csv", index=False)
def sheet54slg():
    global slg4
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                singles4 =(row[5])
            if index == 4:
                doubles4 =(row[6])
            if index == 4:
                triples4 =(row[7])
            if index == 4:
                hrs4 =(row[3])
            if index == 4:
                atbats4 =(row[2])
    #print (singles4)
    #print (doubles4)
    #print (triples4)
    #print (hrs4)
    #print (atbats4)
    slg4 = ((int(float(singles4))) + (int(float(doubles4))*2) + (int(float(triples4))*3) + (int(float(hrs4))*4)) / int(float(atbats4))
    formatobp4 = str(slg4)
    SLG4 = formatobp4[2:5]
    #print (SLG4)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[3, 'Slg'] = SLG4
    df.to_csv("sheet5.csv", index=False)
def sheet55slg():
    global slg5
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                singles5 =(row[5])
            if index == 5:
                doubles5 =(row[6])
            if index == 5:
                triples5 =(row[7])
            if index == 5:
                hrs5 =(row[3])
            if index == 5:
                atbats5 =(row[2])
    #print (singles5)
    #print (doubles5)
    #print (triples5)
    #print (hrs5)
    #print (atbats5)
    slg5 = ((int(float(singles5))) + (int(float(doubles5))*2) + (int(float(triples5))*3) + (int(float(hrs5))*4)) / int(float(atbats5))
    formatobp5 = str(slg5)
    SLG5 = formatobp5[2:5]
    #print (SLG5)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[4, 'Slg'] = SLG5
    df.to_csv("sheet5.csv", index=False)
def sheet56slg():
    global slg6
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                singles6 =(row[5])
            if index == 6:
                doubles6 =(row[6])
            if index == 6:
                triples6 =(row[7])
            if index == 6:
                hrs6 =(row[3])
            if index == 6:
                atbats6 =(row[2])
    #print (singles6)
    #print (doubles6)
    #print (triples6)
    #print (hrs6)
    #print (atbats6)
    slg6 = ((int(float(singles6))) + (int(float(doubles6))*2) + (int(float(triples6))*3) + (int(float(hrs6))*4)) / int(float(atbats6))
    formatobp6 = str(slg6)
    SLG6 = formatobp6[2:5]
    #print (SLG6)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[5, 'Slg'] = SLG6
    df.to_csv("sheet5.csv", index=False)
def sheet57slg():
    global slg7
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                singles7 =(row[5])
            if index == 7:
                doubles7 =(row[6])
            if index == 7:
                triples7 =(row[7])
            if index == 7:
                hrs7 =(row[3])
            if index == 7:
                atbats7 =(row[2])
    #print (singles7)
    #print (doubles7)
    #print (triples7)
    #print (hrs7)
    #print (atbats7)
    slg7 = ((int(float(singles7))) + (int(float(doubles7))*2) + (int(float(triples7))*3) + (int(float(hrs7))*4)) / int(float(atbats7))
    formatobp7 = str(slg7)
    SLG7 = formatobp7[2:5]
    #print (SLG7)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[6, 'Slg'] = SLG7
    df.to_csv("sheet5.csv", index=False)
def sheet58slg():
    global slg8
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                singles8 =(row[5])
            if index == 8:
                doubles8 =(row[6])
            if index == 8:
                triples8 =(row[7])
            if index == 8:
                hrs8 =(row[3])
            if index == 8:
                atbats8 =(row[2])
    #print (singles8)
    #print (doubles8)
    #print (triples8)
    #print (hrs8)
    #print (atbats8)
    slg8 = ((int(float(singles8))) + (int(float(doubles8))*2) + (int(float(triples8))*3) + (int(float(hrs8))*4)) / int(float(atbats8))
    formatobp8 = str(slg8)
    SLG8 = formatobp8[2:5]
    #print (SLG8)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[7, 'Slg'] = SLG8
    df.to_csv("sheet5.csv", index=False)
def sheet59slg():
    global slg9
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                singles9 =(row[5])
            if index == 9:
                doubles9 =(row[6])
            if index == 9:
                triples9 =(row[7])
            if index == 9:
                hrs9 =(row[3])
            if index == 9:
                atbats9 =(row[2])
    #print (singles9)
    #print (doubles9)
    #print (triples9)
    #print (hrs9)
    #print (atbats9)
    slg9 = ((int(float(singles9))) + (int(float(doubles9))*2) + (int(float(triples9))*3) + (int(float(hrs9))*4)) / int(float(atbats9))
    formatobp9 = str(slg9)
    SLG9 = formatobp9[2:5]
    #print (SLG9)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[8, 'Slg'] = SLG9
    df.to_csv("sheet5.csv", index=False)
def sheet51ops():
    ops1 = obp1 + slg1
    formatops1 = str(ops1)
    OPS1 = formatops1[0:5]
    #print (OPS1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[0, 'Ops'] = float(OPS1)
    df.to_csv("sheet5.csv", index=False)
def sheet52ops():
    ops2 = obp2 + slg2
    formatops2 = str(ops2)
    OPS2 = formatops2[0:5]
    #print (OPS2)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[1, 'Ops'] = float(OPS2)
    df.to_csv("sheet5.csv", index=False)
def sheet53ops():
    ops3 = obp3 + slg3
    formatops3 = str(ops3)
    OPS3 = formatops3[0:5]
    #print (OPS3)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[2, 'Ops'] = float(OPS3)
    df.to_csv("sheet5.csv", index=False)
def sheet54ops():
    ops4 = obp4 + slg4
    formatops4 = str(ops4)
    OPS4 = formatops4[0:5]
    #print (OPS4)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[3, 'Ops'] = float(OPS4)
    df.to_csv("sheet5.csv", index=False)
def sheet55ops():
    ops5 = obp5 + slg5
    formatops5 = str(ops5)
    OPS5 = formatops5[0:5]
    #print (OPS5)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[4, 'Ops'] = float(OPS5)
    df.to_csv("sheet5.csv", index=False)
def sheet56ops():
    ops6 = obp6 + slg6
    formatops6 = str(ops6)
    OPS6 = formatops6[0:5]
    #print (OPS6)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[5, 'Ops'] = float(OPS6)
    df.to_csv("sheet5.csv", index=False)
def sheet57ops():
    ops7 = obp7 + slg7
    formatops7 = str(ops7)
    OPS7 = formatops7[0:5]
    #print (OPS7)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[6, 'Ops'] = float(OPS7)
    df.to_csv("sheet5.csv", index=False)
def sheet58ops():
    ops8 = obp8 + slg8
    formatops8 = str(ops8)
    OPS8 = formatops8[0:5]
    #print (OPS8)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[7, 'Ops'] = float(OPS8)
    df.to_csv("sheet5.csv", index=False)
def sheet59ops():
    ops9 = obp9 + slg9
    formatops9 = str(ops9)
    OPS9 = formatops9[0:5]
    #print (OPS9)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[8, 'Ops'] = float(OPS9)
    df.to_csv("sheet5.csv", index=False)
def arches1baa():
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
    #print (hits1)
    #print (atbats1)
    baa1 = int(float(hits1)) / int(float(atbats1))
    formatbaa1 = str(baa1)
    avg1 = formatbaa1[2:5]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[0, 'Ba'] = avg1
    df.to_csv("arches.csv", index=False)
def arches2baa():
    import csv
    with open('arches.csv') as test2:
        csv_reader = csv.reader(test2)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
    #print (hits2)
    #print (atbats2)
    baa2 = int(float(hits2)) / int(float(atbats2))
    formatbaa2 = str(baa2)
    avg2 = formatbaa2[2:5]
    #print (avg2)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[1, 'Ba'] = avg2
    df.to_csv("arches.csv", index=False)
def arches3baa():
    import csv
    with open('arches.csv') as test3:
        csv_reader = csv.reader(test3)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
    #print (hits3)
    #print (atbats3)
    baa3 = int(float(hits3)) / int(float(atbats3))
    formatbaa3 = str(baa3)
    avg3 = formatbaa3[2:5]
    #print (avg3)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[2, 'Ba'] = avg3
    df.to_csv("arches.csv", index=False)
def arches4baa():
    import csv
    with open('arches.csv') as test4:
        csv_reader = csv.reader(test4)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
    #print (hits4)
    #print (atbats4)
    baa4 = int(float(hits4)) / int(float(atbats4))
    formatbaa4 = str(baa4)
    avg4 = formatbaa4[2:5]
    #print (avg4)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[3, 'Ba'] = avg4
    df.to_csv("arches.csv", index=False)
def arches5baa():
    import csv
    with open('arches.csv') as test5:
        csv_reader = csv.reader(test5)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
    #print (hits5)
    #print (atbats5)
    baa5 = int(float(hits5)) / int(float(atbats5))
    formatbaa5 = str(baa5)
    avg5 = formatbaa5[2:5]
    #print (avg5)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[4, 'Ba'] = avg5
    df.to_csv("arches.csv", index=False)
def arches6baa():
    import csv
    with open('arches.csv') as test6:
        csv_reader = csv.reader(test6)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
    #print (hits6)
    #print (atbats6)
    baa6 = int(float(hits6)) / int(float(atbats6))
    formatbaa6 = str(baa6)
    avg6 = formatbaa6[2:5]
    #print (avg6)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[5, 'Ba'] = avg6
    df.to_csv("arches.csv", index=False)
def arches7baa():
    import csv
    with open('arches.csv') as test7:
        csv_reader = csv.reader(test7)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
    #print (hits7)
    #print (atbats7)
    baa7 = int(float(hits7)) / int(float(atbats7))
    formatbaa7 = str(baa7)
    avg7 = formatbaa7[2:5]
    #print (avg7)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[6, 'Ba'] = avg7
    df.to_csv("arches.csv", index=False)
def arches8baa():
    import csv
    with open('arches.csv') as test8:
        csv_reader = csv.reader(test8)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
    #print (hits8)
    #print (atbats8)
    baa8 = int(float(hits8)) / int(float(atbats8))
    formatbaa8 = str(baa8)
    avg8 = formatbaa8[2:5]
    #print (avg8)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[7, 'Ba'] = avg8
    df.to_csv("arches.csv", index=False)
def arches9baa():
    import csv
    with open('arches.csv') as test9:
        csv_reader = csv.reader(test9)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
    #print (hits9)
    #print (atbats9)
    baa9 = int(float(hits9)) / int(float(atbats9))
    formatbaa9 = str(baa9)
    avg9 = formatbaa9[2:5]
    #print (avg9)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[8, 'Ba'] = avg9
    df.to_csv("arches.csv", index=False)
def arches1obp():
    global obp1
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
            if index == 1:
                walks1 =(row[4])
    #print (hits1)
    #print (atbats1)
    #print (walks1)
    obp1 = (int(float(hits1)) + int(float(walks1))) / (int(float(atbats1)) + int(float(walks1)))
    formatobp1 = str(obp1)
    OBP1 = formatobp1[2:5]
    #print (OBP1)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[0, 'Obp'] = OBP1
    df.to_csv("arches.csv", index=False)
def arches2obp():
    global obp2
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
            if index == 2:
                walks2 =(row[4])
    #print (hits2)
    #print (atbats2)
    #print (walks2)
    obp2 = (int(float(hits2)) + int(float(walks2))) / (int(float(atbats2)) + int(float(walks2)))
    formatobp2 = str(obp2)
    OBP2 = formatobp2[2:5]
    #print (OBP2)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[1, 'Obp'] = OBP2
    df.to_csv("arches.csv", index=False)
def arches3obp():
    global obp3
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
            if index == 3:
                walks3 =(row[4])
    #print (hits3)
    #print (atbats3)
    #print (walks3)
    obp3 = (int(float(hits3)) + int(float(walks3))) / (int(float(atbats3)) + int(float(walks3)))
    formatobp3 = str(obp3)
    OBP3 = formatobp3[2:5]
    #print (OBP3)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[2, 'Obp'] = OBP3
    df.to_csv("arches.csv", index=False)
def arches4obp():
    global obp4
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
            if index == 4:
                walks4 =(row[4])
    #print (hits4)
    #print (atbats4)
    #print (walks4)
    obp4 = (int(float(hits4)) + int(float(walks4))) / (int(float(atbats4)) + int(float(walks4)))
    formatobp4 = str(obp4)
    OBP4 = formatobp4[2:5]
    #print (OBP4)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[3, 'Obp'] = OBP4
    df.to_csv("arches.csv", index=False)
def arches5obp():
    global obp5
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
            if index == 5:
                walks5 =(row[4])
    #print (hits5)
    #print (atbats5)
    #print (walks5)
    obp5 = (int(float(hits5)) + int(float(walks5))) / (int(float(atbats5)) + int(float(walks5)))
    formatobp5 = str(obp5)
    OBP5 = formatobp5[2:5]
    #print (OBP5)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[4, 'Obp'] = OBP5
    df.to_csv("arches.csv", index=False)
def arches6obp():
    global obp6
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
            if index == 6:
                walks6 =(row[4])
    #print (hits6)
    #print (atbats6)
    #print (walks6)
    obp6 = (int(float(hits6)) + int(float(walks6))) / (int(float(atbats6)) + int(float(walks6)))
    formatobp6 = str(obp6)
    OBP6 = formatobp6[2:5]
    #print (OBP6)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[5, 'Obp'] = OBP6
    df.to_csv("arches.csv", index=False)
def arches7obp():
    global obp7
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
            if index == 7:
                walks7 =(row[4])
    #print (hits7)
    #print (atbats7)
    #print (walks7)
    obp7 = (int(float(hits7)) + int(float(walks7))) / (int(float(atbats7)) + int(float(walks7)))
    formatobp7 = str(obp7)
    OBP7 = formatobp7[2:5]
    #print (OBP7)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[6, 'Obp'] = OBP7
    df.to_csv("arches.csv", index=False)
def arches8obp():
    global obp8
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
            if index == 8:
                walks8 =(row[4])
    #print (hits8)
    #print (atbats8)
    #print (walks8)
    obp8 = (int(float(hits8)) + int(float(walks8))) / (int(float(atbats8)) + int(float(walks8)))
    formatobp8 = str(obp8)
    OBP8 = formatobp8[2:5]
    #print (OBP8)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[7, 'Obp'] = OBP8
    df.to_csv("arches.csv", index=False)
def arches9obp():
    global obp9
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
            if index == 9:
                walks9 =(row[4])
    #print (hits9)
    #print (atbats9)
    #print (walks9)
    obp9 = (int(float(hits9)) + int(float(walks9))) / (int(float(atbats9)) + int(float(walks9)))
    formatobp9 = str(obp9)
    OBP9 = formatobp9[2:5]
    #print (OBP9)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[8, 'Obp'] = OBP9
    df.to_csv("arches.csv", index=False)
def arches1slg():
    global slg1
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                singles1 =(row[5])
            if index == 1:
                doubles1 =(row[6])
            if index == 1:
                triples1 =(row[7])
            if index == 1:
                hrs1 =(row[3])
            if index == 1:
                atbats1 =(row[2])
    #print (singles1)
    #print (doubles1)
    #print (triples1)
    #print (hrs1)
    #print (atbats1)
    slg1 = ((int(float(singles1))) + (int(float(doubles1))*2) + (int(float(triples1))*3) + (int(float(hrs1))*4)) / int(float(atbats1))
    formatobp1 = str(slg1)
    SLG1 = formatobp1[2:5]
    #print (SLG1)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[0, 'Slg'] = SLG1
    df.to_csv("arches.csv", index=False)
def arches2slg():
    global slg2
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                singles2 =(row[5])
            if index == 2:
                doubles2 =(row[6])
            if index == 2:
                triples2 =(row[7])
            if index == 2:
                hrs2 =(row[3])
            if index == 2:
                atbats2 =(row[2])
    #print (singles2)
    #print (doubles2)
    #print (triples2)
    #print (hrs2)
    #print (atbats2)
    slg2 = ((int(float(singles2))) + (int(float(doubles2))*2) + (int(float(triples2))*3) + (int(float(hrs2))*4)) / int(float(atbats2))
    formatobp2 = str(slg2)
    SLG2 = formatobp2[2:5]
    #print (SLG2)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[1, 'Slg'] = SLG2
    df.to_csv("arches.csv", index=False)
def arches3slg():
    global slg3
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                singles3 =(row[5])
            if index == 3:
                doubles3 =(row[6])
            if index == 3:
                triples3 =(row[7])
            if index == 3:
                hrs3 =(row[3])
            if index == 3:
                atbats3 =(row[2])
    #print (singles3)
    #print (doubles3)
    #print (triples3)
    #print (hrs3)
    #print (atbats3)
    slg3 = ((int(float(singles3))) + (int(float(doubles3))*2) + (int(float(triples3))*3) + (int(float(hrs3))*4)) / int(float(atbats3))
    formatobp3 = str(slg3)
    SLG3 = formatobp3[2:5]
    #print (SLG3)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[2, 'Slg'] = SLG3
    df.to_csv("arches.csv", index=False)
def arches4slg():
    global slg4
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                singles4 =(row[5])
            if index == 4:
                doubles4 =(row[6])
            if index == 4:
                triples4 =(row[7])
            if index == 4:
                hrs4 =(row[3])
            if index == 4:
                atbats4 =(row[2])
    #print (singles4)
    #print (doubles4)
    #print (triples4)
    #print (hrs4)
    #print (atbats4)
    slg4 = ((int(float(singles4))) + (int(float(doubles4))*2) + (int(float(triples4))*3) + (int(float(hrs4))*4)) / int(float(atbats4))
    formatobp4 = str(slg4)
    SLG4 = formatobp4[2:5]
    #print (SLG4)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[3, 'Slg'] = SLG4
    df.to_csv("arches.csv", index=False)
def arches5slg():
    global slg5
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                singles5 =(row[5])
            if index == 5:
                doubles5 =(row[6])
            if index == 5:
                triples5 =(row[7])
            if index == 5:
                hrs5 =(row[3])
            if index == 5:
                atbats5 =(row[2])
    #print (singles5)
    #print (doubles5)
    #print (triples5)
    #print (hrs5)
    #print (atbats5)
    slg5 = ((int(float(singles5))) + (int(float(doubles5))*2) + (int(float(triples5))*3) + (int(float(hrs5))*4)) / int(float(atbats5))
    formatobp5 = str(slg5)
    SLG5 = formatobp5[2:5]
    #print (SLG5)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[4, 'Slg'] = SLG5
    df.to_csv("arches.csv", index=False)
def arches6slg():
    global slg6
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                singles6 =(row[5])
            if index == 6:
                doubles6 =(row[6])
            if index == 6:
                triples6 =(row[7])
            if index == 6:
                hrs6 =(row[3])
            if index == 6:
                atbats6 =(row[2])
    #print (singles6)
    #print (doubles6)
    #print (triples6)
    #print (hrs6)
    #print (atbats6)
    slg6 = ((int(float(singles6))) + (int(float(doubles6))*2) + (int(float(triples6))*3) + (int(float(hrs6))*4)) / int(float(atbats6))
    formatobp6 = str(slg6)
    SLG6 = formatobp6[2:5]
    #print (SLG6)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[5, 'Slg'] = SLG6
    df.to_csv("arches.csv", index=False)
def arches7slg():
    global slg7
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                singles7 =(row[5])
            if index == 7:
                doubles7 =(row[6])
            if index == 7:
                triples7 =(row[7])
            if index == 7:
                hrs7 =(row[3])
            if index == 7:
                atbats7 =(row[2])
    #print (singles7)
    #print (doubles7)
    #print (triples7)
    #print (hrs7)
    #print (atbats7)
    slg7 = ((int(float(singles7))) + (int(float(doubles7))*2) + (int(float(triples7))*3) + (int(float(hrs7))*4)) / int(float(atbats7))
    formatobp7 = str(slg7)
    SLG7 = formatobp7[2:5]
    #print (SLG7)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[6, 'Slg'] = SLG7
    df.to_csv("arches.csv", index=False)
def arches8slg():
    global slg8
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                singles8 =(row[5])
            if index == 8:
                doubles8 =(row[6])
            if index == 8:
                triples8 =(row[7])
            if index == 8:
                hrs8 =(row[3])
            if index == 8:
                atbats8 =(row[2])
    #print (singles8)
    #print (doubles8)
    #print (triples8)
    #print (hrs8)
    #print (atbats8)
    slg8 = ((int(float(singles8))) + (int(float(doubles8))*2) + (int(float(triples8))*3) + (int(float(hrs8))*4)) / int(float(atbats8))
    formatobp8 = str(slg8)
    SLG8 = formatobp8[2:5]
    #print (SLG8)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[7, 'Slg'] = SLG8
    df.to_csv("arches.csv", index=False)
def arches9slg():
    global slg9
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                singles9 =(row[5])
            if index == 9:
                doubles9 =(row[6])
            if index == 9:
                triples9 =(row[7])
            if index == 9:
                hrs9 =(row[3])
            if index == 9:
                atbats9 =(row[2])
    #print (singles9)
    #print (doubles9)
    #print (triples9)
    #print (hrs9)
    #print (atbats9)
    slg9 = ((int(float(singles9))) + (int(float(doubles9))*2) + (int(float(triples9))*3) + (int(float(hrs9))*4)) / int(float(atbats9))
    formatobp9 = str(slg9)
    SLG9 = formatobp9[2:5]
    #print (SLG9)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[8, 'Slg'] = SLG9
    df.to_csv("arches.csv", index=False)
def arches1ops():
    ops1 = obp1 + slg1
    formatops1 = str(ops1)
    OPS1 = formatops1[0:5]
    #print (OPS1)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[0, 'Ops'] = float(OPS1)
    df.to_csv("arches.csv", index=False)
def arches2ops():
    ops2 = obp2 + slg2
    formatops2 = str(ops2)
    OPS2 = formatops2[0:5]
    #print (OPS2)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[1, 'Ops'] = float(OPS2)
    df.to_csv("arches.csv", index=False)
def arches3ops():
    ops3 = obp3 + slg3
    formatops3 = str(ops3)
    OPS3 = formatops3[0:5]
    #print (OPS3)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[2, 'Ops'] = float(OPS3)
    df.to_csv("arches.csv", index=False)
def arches4ops():
    ops4 = obp4 + slg4
    formatops4 = str(ops4)
    OPS4 = formatops4[0:5]
    #print (OPS4)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[3, 'Ops'] = float(OPS4)
    df.to_csv("arches.csv", index=False)
def arches5ops():
    ops5 = obp5 + slg5
    formatops5 = str(ops5)
    OPS5 = formatops5[0:5]
    #print (OPS5)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[4, 'Ops'] = float(OPS5)
    df.to_csv("arches.csv", index=False)
def arches6ops():
    ops6 = obp6 + slg6
    formatops6 = str(ops6)
    OPS6 = formatops6[0:5]
    #print (OPS6)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[5, 'Ops'] = float(OPS6)
    df.to_csv("arches.csv", index=False)
def arches7ops():
    ops7 = obp7 + slg7
    formatops7 = str(ops7)
    OPS7 = formatops7[0:5]
    #print (OPS7)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[6, 'Ops'] = float(OPS7)
    df.to_csv("arches.csv", index=False)
def arches8ops():
    ops8 = obp8 + slg8
    formatops8 = str(ops8)
    OPS8 = formatops8[0:5]
    #print (OPS8)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[7, 'Ops'] = float(OPS8)
    df.to_csv("arches.csv", index=False)
def arches9ops():
    ops9 = obp9 + slg9
    formatops9 = str(ops9)
    OPS9 = formatops9[0:5]
    #print (OPS9)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[8, 'Ops'] = float(OPS9)
    df.to_csv("arches.csv", index=False)
def liberty1baa():
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
    #print (hits1)
    #print (atbats1)
    baa1 = int(float(hits1)) / int(float(atbats1))
    formatbaa1 = str(baa1)
    avg1 = formatbaa1[2:5]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[0, 'Ba'] = avg1
    df.to_csv("liberty.csv", index=False)
def liberty2baa():
    import csv
    with open('liberty.csv') as test2:
        csv_reader = csv.reader(test2)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
    #print (hits2)
    #print (atbats2)
    baa2 = int(float(hits2)) / int(float(atbats2))
    formatbaa2 = str(baa2)
    avg2 = formatbaa2[2:5]
    #print (avg2)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[1, 'Ba'] = avg2
    df.to_csv("liberty.csv", index=False)
def liberty3baa():
    import csv
    with open('liberty.csv') as test3:
        csv_reader = csv.reader(test3)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
    #print (hits3)
    #print (atbats3)
    baa3 = int(float(hits3)) / int(float(atbats3))
    formatbaa3 = str(baa3)
    avg3 = formatbaa3[2:5]
    #print (avg3)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[2, 'Ba'] = avg3
    df.to_csv("liberty.csv", index=False)
def liberty4baa():
    import csv
    with open('liberty.csv') as test4:
        csv_reader = csv.reader(test4)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
    #print (hits4)
    #print (atbats4)
    baa4 = int(float(hits4)) / int(float(atbats4))
    formatbaa4 = str(baa4)
    avg4 = formatbaa4[2:5]
    #print (avg4)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[3, 'Ba'] = avg4
    df.to_csv("liberty.csv", index=False)
def liberty5baa():
    import csv
    with open('liberty.csv') as test5:
        csv_reader = csv.reader(test5)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
    #print (hits5)
    #print (atbats5)
    baa5 = int(float(hits5)) / int(float(atbats5))
    formatbaa5 = str(baa5)
    avg5 = formatbaa5[2:5]
    #print (avg5)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[4, 'Ba'] = avg5
    df.to_csv("liberty.csv", index=False)
def liberty6baa():
    import csv
    with open('liberty.csv') as test6:
        csv_reader = csv.reader(test6)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
    #print (hits6)
    #print (atbats6)
    baa6 = int(float(hits6)) / int(float(atbats6))
    formatbaa6 = str(baa6)
    avg6 = formatbaa6[2:5]
    #print (avg6)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[5, 'Ba'] = avg6
    df.to_csv("liberty.csv", index=False)
def liberty7baa():
    import csv
    with open('liberty.csv') as test7:
        csv_reader = csv.reader(test7)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
    #print (hits7)
    #print (atbats7)
    baa7 = int(float(hits7)) / int(float(atbats7))
    formatbaa7 = str(baa7)
    avg7 = formatbaa7[2:5]
    #print (avg7)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[6, 'Ba'] = avg7
    df.to_csv("liberty.csv", index=False)
def liberty8baa():
    import csv
    with open('liberty.csv') as test8:
        csv_reader = csv.reader(test8)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
    #print (hits8)
    #print (atbats8)
    baa8 = int(float(hits8)) / int(float(atbats8))
    formatbaa8 = str(baa8)
    avg8 = formatbaa8[2:5]
    #print (avg8)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[7, 'Ba'] = avg8
    df.to_csv("liberty.csv", index=False)
def liberty9baa():
    import csv
    with open('liberty.csv') as test9:
        csv_reader = csv.reader(test9)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
    #print (hits9)
    #print (atbats9)
    baa9 = int(float(hits9)) / int(float(atbats9))
    formatbaa9 = str(baa9)
    avg9 = formatbaa9[2:5]
    #print (avg9)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[8, 'Ba'] = avg9
    df.to_csv("liberty.csv", index=False)
def liberty1obp():
    global obp1
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
            if index == 1:
                walks1 =(row[4])
    #print (hits1)
    #print (atbats1)
    #print (walks1)
    obp1 = (int(float(hits1)) + int(float(walks1))) / (int(float(atbats1)) + int(float(walks1)))
    formatobp1 = str(obp1)
    OBP1 = formatobp1[2:5]
    #print (OBP1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[0, 'Obp'] = OBP1
    df.to_csv("liberty.csv", index=False)
def liberty2obp():
    global obp2
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
            if index == 2:
                walks2 =(row[4])
    #print (hits2)
    #print (atbats2)
    #print (walks2)
    obp2 = (int(float(hits2)) + int(float(walks2))) / (int(float(atbats2)) + int(float(walks2)))
    formatobp2 = str(obp2)
    OBP2 = formatobp2[2:5]
    #print (OBP2)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[1, 'Obp'] = OBP2
    df.to_csv("liberty.csv", index=False)
def liberty3obp():
    global obp3
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
            if index == 3:
                walks3 =(row[4])
    #print (hits3)
    #print (atbats3)
    #print (walks3)
    obp3 = (int(float(hits3)) + int(float(walks3))) / (int(float(atbats3)) + int(float(walks3)))
    formatobp3 = str(obp3)
    OBP3 = formatobp3[2:5]
    #print (OBP3)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[2, 'Obp'] = OBP3
    df.to_csv("liberty.csv", index=False)
def liberty4obp():
    global obp4
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
            if index == 4:
                walks4 =(row[4])
    #print (hits4)
    #print (atbats4)
    #print (walks4)
    obp4 = (int(float(hits4)) + int(float(walks4))) / (int(float(atbats4)) + int(float(walks4)))
    formatobp4 = str(obp4)
    OBP4 = formatobp4[2:5]
    #print (OBP4)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[3, 'Obp'] = OBP4
    df.to_csv("liberty.csv", index=False)
def liberty5obp():
    global obp5
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
            if index == 5:
                walks5 =(row[4])
    #print (hits5)
    #print (atbats5)
    #print (walks5)
    obp5 = (int(float(hits5)) + int(float(walks5))) / (int(float(atbats5)) + int(float(walks5)))
    formatobp5 = str(obp5)
    OBP5 = formatobp5[2:5]
    #print (OBP5)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[4, 'Obp'] = OBP5
    df.to_csv("liberty.csv", index=False)
def liberty6obp():
    global obp6
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
            if index == 6:
                walks6 =(row[4])
    #print (hits6)
    #print (atbats6)
    #print (walks6)
    obp6 = (int(float(hits6)) + int(float(walks6))) / (int(float(atbats6)) + int(float(walks6)))
    formatobp6 = str(obp6)
    OBP6 = formatobp6[2:5]
    #print (OBP6)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[5, 'Obp'] = OBP6
    df.to_csv("liberty.csv", index=False)
def liberty7obp():
    global obp7
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
            if index == 7:
                walks7 =(row[4])
    #print (hits7)
    #print (atbats7)
    #print (walks7)
    obp7 = (int(float(hits7)) + int(float(walks7))) / (int(float(atbats7)) + int(float(walks7)))
    formatobp7 = str(obp7)
    OBP7 = formatobp7[2:5]
    #print (OBP7)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[6, 'Obp'] = OBP7
    df.to_csv("liberty.csv", index=False)
def liberty8obp():
    global obp8
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
            if index == 8:
                walks8 =(row[4])
    #print (hits8)
    #print (atbats8)
    #print (walks8)
    obp8 = (int(float(hits8)) + int(float(walks8))) / (int(float(atbats8)) + int(float(walks8)))
    formatobp8 = str(obp8)
    OBP8 = formatobp8[2:5]
    #print (OBP8)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[7, 'Obp'] = OBP8
    df.to_csv("liberty.csv", index=False)
def liberty9obp():
    global obp9
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
            if index == 9:
                walks9 =(row[4])
    #print (hits9)
    #print (atbats9)
    #print (walks9)
    obp9 = (int(float(hits9)) + int(float(walks9))) / (int(float(atbats9)) + int(float(walks9)))
    formatobp9 = str(obp9)
    OBP9 = formatobp9[2:5]
    #print (OBP9)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[8, 'Obp'] = OBP9
    df.to_csv("liberty.csv", index=False)
def liberty1slg():
    global slg1
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                singles1 =(row[5])
            if index == 1:
                doubles1 =(row[6])
            if index == 1:
                triples1 =(row[7])
            if index == 1:
                hrs1 =(row[3])
            if index == 1:
                atbats1 =(row[2])
    #print (singles1)
    #print (doubles1)
    #print (triples1)
    #print (hrs1)
    #print (atbats1)
    slg1 = ((int(float(singles1))) + (int(float(doubles1))*2) + (int(float(triples1))*3) + (int(float(hrs1))*4)) / int(float(atbats1))
    formatobp1 = str(slg1)
    SLG1 = formatobp1[2:5]
    #print (SLG1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[0, 'Slg'] = SLG1
    df.to_csv("liberty.csv", index=False)
def liberty2slg():
    global slg2
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                singles2 =(row[5])
            if index == 2:
                doubles2 =(row[6])
            if index == 2:
                triples2 =(row[7])
            if index == 2:
                hrs2 =(row[3])
            if index == 2:
                atbats2 =(row[2])
    #print (singles2)
    #print (doubles2)
    #print (triples2)
    #print (hrs2)
    #print (atbats2)
    slg2 = ((int(float(singles2))) + (int(float(doubles2))*2) + (int(float(triples2))*3) + (int(float(hrs2))*4)) / int(float(atbats2))
    formatobp2 = str(slg2)
    SLG2 = formatobp2[2:5]
    #print (SLG2)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[1, 'Slg'] = SLG2
    df.to_csv("liberty.csv", index=False)
def liberty3slg():
    global slg3
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                singles3 =(row[5])
            if index == 3:
                doubles3 =(row[6])
            if index == 3:
                triples3 =(row[7])
            if index == 3:
                hrs3 =(row[3])
            if index == 3:
                atbats3 =(row[2])
    #print (singles3)
    #print (doubles3)
    #print (triples3)
    #print (hrs3)
    #print (atbats3)
    slg3 = ((int(float(singles3))) + (int(float(doubles3))*2) + (int(float(triples3))*3) + (int(float(hrs3))*4)) / int(float(atbats3))
    formatobp3 = str(slg3)
    SLG3 = formatobp3[2:5]
    #print (SLG3)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[2, 'Slg'] = SLG3
    df.to_csv("liberty.csv", index=False)
def liberty4slg():
    global slg4
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                singles4 =(row[5])
            if index == 4:
                doubles4 =(row[6])
            if index == 4:
                triples4 =(row[7])
            if index == 4:
                hrs4 =(row[3])
            if index == 4:
                atbats4 =(row[2])
    #print (singles4)
    #print (doubles4)
    #print (triples4)
    #print (hrs4)
    #print (atbats4)
    slg4 = ((int(float(singles4))) + (int(float(doubles4))*2) + (int(float(triples4))*3) + (int(float(hrs4))*4)) / int(float(atbats4))
    formatobp4 = str(slg4)
    SLG4 = formatobp4[2:5]
    #print (SLG4)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[3, 'Slg'] = SLG4
    df.to_csv("liberty.csv", index=False)
def liberty5slg():
    global slg5
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                singles5 =(row[5])
            if index == 5:
                doubles5 =(row[6])
            if index == 5:
                triples5 =(row[7])
            if index == 5:
                hrs5 =(row[3])
            if index == 5:
                atbats5 =(row[2])
    #print (singles5)
    #print (doubles5)
    #print (triples5)
    #print (hrs5)
    #print (atbats5)
    slg5 = ((int(float(singles5))) + (int(float(doubles5))*2) + (int(float(triples5))*3) + (int(float(hrs5))*4)) / int(float(atbats5))
    formatobp5 = str(slg5)
    SLG5 = formatobp5[2:5]
    #print (SLG5)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[4, 'Slg'] = SLG5
    df.to_csv("liberty.csv", index=False)
def liberty6slg():
    global slg6
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                singles6 =(row[5])
            if index == 6:
                doubles6 =(row[6])
            if index == 6:
                triples6 =(row[7])
            if index == 6:
                hrs6 =(row[3])
            if index == 6:
                atbats6 =(row[2])
    #print (singles6)
    #print (doubles6)
    #print (triples6)
    #print (hrs6)
    #print (atbats6)
    slg6 = ((int(float(singles6))) + (int(float(doubles6))*2) + (int(float(triples6))*3) + (int(float(hrs6))*4)) / int(float(atbats6))
    formatobp6 = str(slg6)
    SLG6 = formatobp6[2:5]
    #print (SLG6)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[5, 'Slg'] = SLG6
    df.to_csv("liberty.csv", index=False)
def liberty7slg():
    global slg7
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                singles7 =(row[5])
            if index == 7:
                doubles7 =(row[6])
            if index == 7:
                triples7 =(row[7])
            if index == 7:
                hrs7 =(row[3])
            if index == 7:
                atbats7 =(row[2])
    #print (singles7)
    #print (doubles7)
    #print (triples7)
    #print (hrs7)
    #print (atbats7)
    slg7 = ((int(float(singles7))) + (int(float(doubles7))*2) + (int(float(triples7))*3) + (int(float(hrs7))*4)) / int(float(atbats7))
    formatobp7 = str(slg7)
    SLG7 = formatobp7[2:5]
    #print (SLG7)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[6, 'Slg'] = SLG7
    df.to_csv("liberty.csv", index=False)
def liberty8slg():
    global slg8
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                singles8 =(row[5])
            if index == 8:
                doubles8 =(row[6])
            if index == 8:
                triples8 =(row[7])
            if index == 8:
                hrs8 =(row[3])
            if index == 8:
                atbats8 =(row[2])
    #print (singles8)
    #print (doubles8)
    #print (triples8)
    #print (hrs8)
    #print (atbats8)
    slg8 = ((int(float(singles8))) + (int(float(doubles8))*2) + (int(float(triples8))*3) + (int(float(hrs8))*4)) / int(float(atbats8))
    formatobp8 = str(slg8)
    SLG8 = formatobp8[2:5]
    #print (SLG8)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[7, 'Slg'] = SLG8
    df.to_csv("liberty.csv", index=False)
def liberty9slg():
    global slg9
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                singles9 =(row[5])
            if index == 9:
                doubles9 =(row[6])
            if index == 9:
                triples9 =(row[7])
            if index == 9:
                hrs9 =(row[3])
            if index == 9:
                atbats9 =(row[2])
    #print (singles9)
    #print (doubles9)
    #print (triples9)
    #print (hrs9)
    #print (atbats9)
    slg9 = ((int(float(singles9))) + (int(float(doubles9))*2) + (int(float(triples9))*3) + (int(float(hrs9))*4)) / int(float(atbats9))
    formatobp9 = str(slg9)
    SLG9 = formatobp9[2:5]
    #print (SLG9)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[8, 'Slg'] = SLG9
    df.to_csv("liberty.csv", index=False)
def liberty1ops():
    ops1 = obp1 + slg1
    formatops1 = str(ops1)
    OPS1 = formatops1[0:5]
    #print (OPS1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[0, 'Ops'] = float(OPS1)
    df.to_csv("liberty.csv", index=False)
def liberty2ops():
    ops2 = obp2 + slg2
    formatops2 = str(ops2)
    OPS2 = formatops2[0:5]
    #print (OPS2)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[1, 'Ops'] = float(OPS2)
    df.to_csv("liberty.csv", index=False)
def liberty3ops():
    ops3 = obp3 + slg3
    formatops3 = str(ops3)
    OPS3 = formatops3[0:5]
    #print (OPS3)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[2, 'Ops'] = float(OPS3)
    df.to_csv("liberty.csv", index=False)
def liberty4ops():
    ops4 = obp4 + slg4
    formatops4 = str(ops4)
    OPS4 = formatops4[0:5]
    #print (OPS4)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[3, 'Ops'] = float(OPS4)
    df.to_csv("liberty.csv", index=False)
def liberty5ops():
    ops5 = obp5 + slg5
    formatops5 = str(ops5)
    OPS5 = formatops5[0:5]
    #print (OPS5)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[4, 'Ops'] = float(OPS5)
    df.to_csv("liberty.csv", index=False)
def liberty6ops():
    ops6 = obp6 + slg6
    formatops6 = str(ops6)
    OPS6 = formatops6[0:5]
    #print (OPS6)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[5, 'Ops'] = float(OPS6)
    df.to_csv("liberty.csv", index=False)
def liberty7ops():
    ops7 = obp7 + slg7
    formatops7 = str(ops7)
    OPS7 = formatops7[0:5]
    #print (OPS7)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[6, 'Ops'] = float(OPS7)
    df.to_csv("liberty.csv", index=False)
def liberty8ops():
    ops8 = obp8 + slg8
    formatops8 = str(ops8)
    OPS8 = formatops8[0:5]
    #print (OPS8)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[7, 'Ops'] = float(OPS8)
    df.to_csv("liberty.csv", index=False)
def liberty9ops():
    ops9 = obp9 + slg9
    formatops9 = str(ops9)
    OPS9 = formatops9[0:5]
    #print (OPS9)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[8, 'Ops'] = float(OPS9)
    df.to_csv("liberty.csv", index=False)
def knights1baa():
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
    #print (hits1)
    #print (atbats1)
    baa1 = int(float(hits1)) / int(float(atbats1))
    formatbaa1 = str(baa1)
    avg1 = formatbaa1[2:5]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[0, 'Ba'] = avg1
    df.to_csv("knights.csv", index=False)
def knights2baa():
    import csv
    with open('knights.csv') as test2:
        csv_reader = csv.reader(test2)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
    #print (hits2)
    #print (atbats2)
    baa2 = int(float(hits2)) / int(float(atbats2))
    formatbaa2 = str(baa2)
    avg2 = formatbaa2[2:5]
    #print (avg2)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[1, 'Ba'] = avg2
    df.to_csv("knights.csv", index=False)
def knights3baa():
    import csv
    with open('knights.csv') as test3:
        csv_reader = csv.reader(test3)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
    #print (hits3)
    #print (atbats3)
    baa3 = int(float(hits3)) / int(float(atbats3))
    formatbaa3 = str(baa3)
    avg3 = formatbaa3[2:5]
    #print (avg3)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[2, 'Ba'] = avg3
    df.to_csv("knights.csv", index=False)
def knights4baa():
    import csv
    with open('knights.csv') as test4:
        csv_reader = csv.reader(test4)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
    #print (hits4)
    #print (atbats4)
    baa4 = int(float(hits4)) / int(float(atbats4))
    formatbaa4 = str(baa4)
    avg4 = formatbaa4[2:5]
    #print (avg4)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[3, 'Ba'] = avg4
    df.to_csv("knights.csv", index=False)
def knights5baa():
    import csv
    with open('knights.csv') as test5:
        csv_reader = csv.reader(test5)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
    #print (hits5)
    #print (atbats5)
    baa5 = int(float(hits5)) / int(float(atbats5))
    formatbaa5 = str(baa5)
    avg5 = formatbaa5[2:5]
    #print (avg5)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[4, 'Ba'] = avg5
    df.to_csv("knights.csv", index=False)
def knights6baa():
    import csv
    with open('knights.csv') as test6:
        csv_reader = csv.reader(test6)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
    #print (hits6)
    #print (atbats6)
    baa6 = int(float(hits6)) / int(float(atbats6))
    formatbaa6 = str(baa6)
    avg6 = formatbaa6[2:5]
    #print (avg6)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[5, 'Ba'] = avg6
    df.to_csv("knights.csv", index=False)
def knights7baa():
    import csv
    with open('knights.csv') as test7:
        csv_reader = csv.reader(test7)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
    #print (hits7)
    #print (atbats7)
    baa7 = int(float(hits7)) / int(float(atbats7))
    formatbaa7 = str(baa7)
    avg7 = formatbaa7[2:5]
    #print (avg7)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[6, 'Ba'] = avg7
    df.to_csv("knights.csv", index=False)
def knights8baa():
    import csv
    with open('knights.csv') as test8:
        csv_reader = csv.reader(test8)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
    #print (hits8)
    #print (atbats8)
    baa8 = int(float(hits8)) / int(float(atbats8))
    formatbaa8 = str(baa8)
    avg8 = formatbaa8[2:5]
    #print (avg8)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[7, 'Ba'] = avg8
    df.to_csv("knights.csv", index=False)
def knights9baa():
    import csv
    with open('knights.csv') as test9:
        csv_reader = csv.reader(test9)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
    #print (hits9)
    #print (atbats9)
    baa9 = int(float(hits9)) / int(float(atbats9))
    formatbaa9 = str(baa9)
    avg9 = formatbaa9[2:5]
    #print (avg9)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[8, 'Ba'] = avg9
    df.to_csv("knights.csv", index=False)
def knights1obp():
    global obp1
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
            if index == 1:
                walks1 =(row[4])
    #print (hits1)
    #print (atbats1)
    #print (walks1)
    obp1 = (int(float(hits1)) + int(float(walks1))) / (int(float(atbats1)) + int(float(walks1)))
    formatobp1 = str(obp1)
    OBP1 = formatobp1[2:5]
    #print (OBP1)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[0, 'Obp'] = OBP1
    df.to_csv("knights.csv", index=False)
def knights2obp():
    global obp2
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
            if index == 2:
                walks2 =(row[4])
    #print (hits2)
    #print (atbats2)
    #print (walks2)
    obp2 = (int(float(hits2)) + int(float(walks2))) / (int(float(atbats2)) + int(float(walks2)))
    formatobp2 = str(obp2)
    OBP2 = formatobp2[2:5]
    #print (OBP2)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[1, 'Obp'] = OBP2
    df.to_csv("knights.csv", index=False)
def knights3obp():
    global obp3
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
            if index == 3:
                walks3 =(row[4])
    #print (hits3)
    #print (atbats3)
    #print (walks3)
    obp3 = (int(float(hits3)) + int(float(walks3))) / (int(float(atbats3)) + int(float(walks3)))
    formatobp3 = str(obp3)
    OBP3 = formatobp3[2:5]
    #print (OBP3)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[2, 'Obp'] = OBP3
    df.to_csv("knights.csv", index=False)
def knights4obp():
    global obp4
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
            if index == 4:
                walks4 =(row[4])
    #print (hits4)
    #print (atbats4)
    #print (walks4)
    obp4 = (int(float(hits4)) + int(float(walks4))) / (int(float(atbats4)) + int(float(walks4)))
    formatobp4 = str(obp4)
    OBP4 = formatobp4[2:5]
    #print (OBP4)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[3, 'Obp'] = OBP4
    df.to_csv("knights.csv", index=False)
def knights5obp():
    global obp5
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
            if index == 5:
                walks5 =(row[4])
    #print (hits5)
    #print (atbats5)
    #print (walks5)
    obp5 = (int(float(hits5)) + int(float(walks5))) / (int(float(atbats5)) + int(float(walks5)))
    formatobp5 = str(obp5)
    OBP5 = formatobp5[2:5]
    #print (OBP5)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[4, 'Obp'] = OBP5
    df.to_csv("knights.csv", index=False)
def knights6obp():
    global obp6
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
            if index == 6:
                walks6 =(row[4])
    #print (hits6)
    #print (atbats6)
    #print (walks6)
    obp6 = (int(float(hits6)) + int(float(walks6))) / (int(float(atbats6)) + int(float(walks6)))
    formatobp6 = str(obp6)
    OBP6 = formatobp6[2:5]
    #print (OBP6)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[5, 'Obp'] = OBP6
    df.to_csv("knights.csv", index=False)
def knights7obp():
    global obp7
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
            if index == 7:
                walks7 =(row[4])
    #print (hits7)
    #print (atbats7)
    #print (walks7)
    obp7 = (int(float(hits7)) + int(float(walks7))) / (int(float(atbats7)) + int(float(walks7)))
    formatobp7 = str(obp7)
    OBP7 = formatobp7[2:5]
    #print (OBP7)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[6, 'Obp'] = OBP7
    df.to_csv("knights.csv", index=False)
def knights8obp():
    global obp8
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
            if index == 8:
                walks8 =(row[4])
    #print (hits8)
    #print (atbats8)
    #print (walks8)
    obp8 = (int(float(hits8)) + int(float(walks8))) / (int(float(atbats8)) + int(float(walks8)))
    formatobp8 = str(obp8)
    OBP8 = formatobp8[2:5]
    #print (OBP8)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[7, 'Obp'] = OBP8
    df.to_csv("knights.csv", index=False)
def knights9obp():
    global obp9
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
            if index == 9:
                walks9 =(row[4])
    #print (hits9)
    #print (atbats9)
    #print (walks9)
    obp9 = (int(float(hits9)) + int(float(walks9))) / (int(float(atbats9)) + int(float(walks9)))
    formatobp9 = str(obp9)
    OBP9 = formatobp9[2:5]
    #print (OBP9)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[8, 'Obp'] = OBP9
    df.to_csv("knights.csv", index=False)
def knights1slg():
    global slg1
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                singles1 =(row[5])
            if index == 1:
                doubles1 =(row[6])
            if index == 1:
                triples1 =(row[7])
            if index == 1:
                hrs1 =(row[3])
            if index == 1:
                atbats1 =(row[2])
    #print (singles1)
    #print (doubles1)
    #print (triples1)
    #print (hrs1)
    #print (atbats1)
    slg1 = ((int(float(singles1))) + (int(float(doubles1))*2) + (int(float(triples1))*3) + (int(float(hrs1))*4)) / int(float(atbats1))
    formatobp1 = str(slg1)
    SLG1 = formatobp1[2:5]
    #print (SLG1)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[0, 'Slg'] = SLG1
    df.to_csv("knights.csv", index=False)
def knights2slg():
    global slg2
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                singles2 =(row[5])
            if index == 2:
                doubles2 =(row[6])
            if index == 2:
                triples2 =(row[7])
            if index == 2:
                hrs2 =(row[3])
            if index == 2:
                atbats2 =(row[2])
    #print (singles2)
    #print (doubles2)
    #print (triples2)
    #print (hrs2)
    #print (atbats2)
    slg2 = ((int(float(singles2))) + (int(float(doubles2))*2) + (int(float(triples2))*3) + (int(float(hrs2))*4)) / int(float(atbats2))
    formatobp2 = str(slg2)
    SLG2 = formatobp2[2:5]
    #print (SLG2)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[1, 'Slg'] = SLG2
    df.to_csv("knights.csv", index=False)
def knights3slg():
    global slg3
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                singles3 =(row[5])
            if index == 3:
                doubles3 =(row[6])
            if index == 3:
                triples3 =(row[7])
            if index == 3:
                hrs3 =(row[3])
            if index == 3:
                atbats3 =(row[2])
    #print (singles3)
    #print (doubles3)
    #print (triples3)
    #print (hrs3)
    #print (atbats3)
    slg3 = ((int(float(singles3))) + (int(float(doubles3))*2) + (int(float(triples3))*3) + (int(float(hrs3))*4)) / int(float(atbats3))
    formatobp3 = str(slg3)
    SLG3 = formatobp3[2:5]
    #print (SLG3)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[2, 'Slg'] = SLG3
    df.to_csv("knights.csv", index=False)
def knights4slg():
    global slg4
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                singles4 =(row[5])
            if index == 4:
                doubles4 =(row[6])
            if index == 4:
                triples4 =(row[7])
            if index == 4:
                hrs4 =(row[3])
            if index == 4:
                atbats4 =(row[2])
    #print (singles4)
    #print (doubles4)
    #print (triples4)
    #print (hrs4)
    #print (atbats4)
    slg4 = ((int(float(singles4))) + (int(float(doubles4))*2) + (int(float(triples4))*3) + (int(float(hrs4))*4)) / int(float(atbats4))
    formatobp4 = str(slg4)
    SLG4 = formatobp4[2:5]
    #print (SLG4)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[3, 'Slg'] = SLG4
    df.to_csv("knights.csv", index=False)
def knights5slg():
    global slg5
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                singles5 =(row[5])
            if index == 5:
                doubles5 =(row[6])
            if index == 5:
                triples5 =(row[7])
            if index == 5:
                hrs5 =(row[3])
            if index == 5:
                atbats5 =(row[2])
    #print (singles5)
    #print (doubles5)
    #print (triples5)
    #print (hrs5)
    #print (atbats5)
    slg5 = ((int(float(singles5))) + (int(float(doubles5))*2) + (int(float(triples5))*3) + (int(float(hrs5))*4)) / int(float(atbats5))
    formatobp5 = str(slg5)
    SLG5 = formatobp5[2:5]
    #print (SLG5)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[4, 'Slg'] = SLG5
    df.to_csv("knights.csv", index=False)
def knights6slg():
    global slg6
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                singles6 =(row[5])
            if index == 6:
                doubles6 =(row[6])
            if index == 6:
                triples6 =(row[7])
            if index == 6:
                hrs6 =(row[3])
            if index == 6:
                atbats6 =(row[2])
    #print (singles6)
    #print (doubles6)
    #print (triples6)
    #print (hrs6)
    #print (atbats6)
    slg6 = ((int(float(singles6))) + (int(float(doubles6))*2) + (int(float(triples6))*3) + (int(float(hrs6))*4)) / int(float(atbats6))
    formatobp6 = str(slg6)
    SLG6 = formatobp6[2:5]
    #print (SLG6)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[5, 'Slg'] = SLG6
    df.to_csv("knights.csv", index=False)
def knights7slg():
    global slg7
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                singles7 =(row[5])
            if index == 7:
                doubles7 =(row[6])
            if index == 7:
                triples7 =(row[7])
            if index == 7:
                hrs7 =(row[3])
            if index == 7:
                atbats7 =(row[2])
    #print (singles7)
    #print (doubles7)
    #print (triples7)
    #print (hrs7)
    #print (atbats7)
    slg7 = ((int(float(singles7))) + (int(float(doubles7))*2) + (int(float(triples7))*3) + (int(float(hrs7))*4)) / int(float(atbats7))
    formatobp7 = str(slg7)
    SLG7 = formatobp7[2:5]
    #print (SLG7)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[6, 'Slg'] = SLG7
    df.to_csv("knights.csv", index=False)
def knights8slg():
    global slg8
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                singles8 =(row[5])
            if index == 8:
                doubles8 =(row[6])
            if index == 8:
                triples8 =(row[7])
            if index == 8:
                hrs8 =(row[3])
            if index == 8:
                atbats8 =(row[2])
    #print (singles8)
    #print (doubles8)
    #print (triples8)
    #print (hrs8)
    #print (atbats8)
    slg8 = ((int(float(singles8))) + (int(float(doubles8))*2) + (int(float(triples8))*3) + (int(float(hrs8))*4)) / int(float(atbats8))
    formatobp8 = str(slg8)
    SLG8 = formatobp8[2:5]
    #print (SLG8)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[7, 'Slg'] = SLG8
    df.to_csv("knights.csv", index=False)
def knights9slg():
    global slg9
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                singles9 =(row[5])
            if index == 9:
                doubles9 =(row[6])
            if index == 9:
                triples9 =(row[7])
            if index == 9:
                hrs9 =(row[3])
            if index == 9:
                atbats9 =(row[2])
    #print (singles9)
    #print (doubles9)
    #print (triples9)
    #print (hrs9)
    #print (atbats9)
    slg9 = ((int(float(singles9))) + (int(float(doubles9))*2) + (int(float(triples9))*3) + (int(float(hrs9))*4)) / int(float(atbats9))
    formatobp9 = str(slg9)
    SLG9 = formatobp9[2:5]
    #print (SLG9)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[8, 'Slg'] = SLG9
    df.to_csv("knights.csv", index=False)
def knights1ops():
    ops1 = obp1 + slg1
    formatops1 = str(ops1)
    OPS1 = formatops1[0:5]
    #print (OPS1)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[0, 'Ops'] = float(OPS1)
    df.to_csv("knights.csv", index=False)
def knights2ops():
    ops2 = obp2 + slg2
    formatops2 = str(ops2)
    OPS2 = formatops2[0:5]
    #print (OPS2)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[1, 'Ops'] = float(OPS2)
    df.to_csv("knights.csv", index=False)
def knights3ops():
    ops3 = obp3 + slg3
    formatops3 = str(ops3)
    OPS3 = formatops3[0:5]
    #print (OPS3)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[2, 'Ops'] = float(OPS3)
    df.to_csv("knights.csv", index=False)
def knights4ops():
    ops4 = obp4 + slg4
    formatops4 = str(ops4)
    OPS4 = formatops4[0:5]
    #print (OPS4)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[3, 'Ops'] = float(OPS4)
    df.to_csv("knights.csv", index=False)
def knights5ops():
    ops5 = obp5 + slg5
    formatops5 = str(ops5)
    OPS5 = formatops5[0:5]
    #print (OPS5)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[4, 'Ops'] = float(OPS5)
    df.to_csv("knights.csv", index=False)
def knights6ops():
    ops6 = obp6 + slg6
    formatops6 = str(ops6)
    OPS6 = formatops6[0:5]
    #print (OPS6)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[5, 'Ops'] = float(OPS6)
    df.to_csv("knights.csv", index=False)
def knights7ops():
    ops7 = obp7 + slg7
    formatops7 = str(ops7)
    OPS7 = formatops7[0:5]
    #print (OPS7)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[6, 'Ops'] = float(OPS7)
    df.to_csv("knights.csv", index=False)
def knights8ops():
    ops8 = obp8 + slg8
    formatops8 = str(ops8)
    OPS8 = formatops8[0:5]
    #print (OPS8)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[7, 'Ops'] = float(OPS8)
    df.to_csv("knights.csv", index=False)
def knights9ops():
    ops9 = obp9 + slg9
    formatops9 = str(ops9)
    OPS9 = formatops9[0:5]
    #print (OPS9)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[8, 'Ops'] = float(OPS9)
    df.to_csv("knights.csv", index=False)
def lillies1baa():
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
    #print (hits1)
    #print (atbats1)
    baa1 = int(float(hits1)) / int(float(atbats1))
    formatbaa1 = str(baa1)
    avg1 = formatbaa1[2:5]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[0, 'Ba'] = avg1
    df.to_csv("lillies.csv", index=False)
def lillies2baa():
    import csv
    with open('lillies.csv') as test2:
        csv_reader = csv.reader(test2)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
    #print (hits2)
    #print (atbats2)
    baa2 = int(float(hits2)) / int(float(atbats2))
    formatbaa2 = str(baa2)
    avg2 = formatbaa2[2:5]
    #print (avg2)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[1, 'Ba'] = avg2
    df.to_csv("lillies.csv", index=False)
def lillies3baa():
    import csv
    with open('lillies.csv') as test3:
        csv_reader = csv.reader(test3)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
    #print (hits3)
    #print (atbats3)
    baa3 = int(float(hits3)) / int(float(atbats3))
    formatbaa3 = str(baa3)
    avg3 = formatbaa3[2:5]
    #print (avg3)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[2, 'Ba'] = avg3
    df.to_csv("lillies.csv", index=False)
def lillies4baa():
    import csv
    with open('lillies.csv') as test4:
        csv_reader = csv.reader(test4)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
    #print (hits4)
    #print (atbats4)
    baa4 = int(float(hits4)) / int(float(atbats4))
    formatbaa4 = str(baa4)
    avg4 = formatbaa4[2:5]
    #print (avg4)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[3, 'Ba'] = avg4
    df.to_csv("lillies.csv", index=False)
def lillies5baa():
    import csv
    with open('lillies.csv') as test5:
        csv_reader = csv.reader(test5)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
    #print (hits5)
    #print (atbats5)
    baa5 = int(float(hits5)) / int(float(atbats5))
    formatbaa5 = str(baa5)
    avg5 = formatbaa5[2:5]
    #print (avg5)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[4, 'Ba'] = avg5
    df.to_csv("lillies.csv", index=False)
def lillies6baa():
    import csv
    with open('lillies.csv') as test6:
        csv_reader = csv.reader(test6)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
    #print (hits6)
    #print (atbats6)
    baa6 = int(float(hits6)) / int(float(atbats6))
    formatbaa6 = str(baa6)
    avg6 = formatbaa6[2:5]
    #print (avg6)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[5, 'Ba'] = avg6
    df.to_csv("lillies.csv", index=False)
def lillies7baa():
    import csv
    with open('lillies.csv') as test7:
        csv_reader = csv.reader(test7)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
    #print (hits7)
    #print (atbats7)
    baa7 = int(float(hits7)) / int(float(atbats7))
    formatbaa7 = str(baa7)
    avg7 = formatbaa7[2:5]
    #print (avg7)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[6, 'Ba'] = avg7
    df.to_csv("lillies.csv", index=False)
def lillies8baa():
    import csv
    with open('lillies.csv') as test8:
        csv_reader = csv.reader(test8)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
    #print (hits8)
    #print (atbats8)
    baa8 = int(float(hits8)) / int(float(atbats8))
    formatbaa8 = str(baa8)
    avg8 = formatbaa8[2:5]
    #print (avg8)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[7, 'Ba'] = avg8
    df.to_csv("lillies.csv", index=False)
def lillies9baa():
    import csv
    with open('lillies.csv') as test9:
        csv_reader = csv.reader(test9)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
    #print (hits9)
    #print (atbats9)
    baa9 = int(float(hits9)) / int(float(atbats9))
    formatbaa9 = str(baa9)
    avg9 = formatbaa9[2:5]
    #print (avg9)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[8, 'Ba'] = avg9
    df.to_csv("lillies.csv", index=False)
def lillies1obp():
    global obp1
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
            if index == 1:
                walks1 =(row[4])
    #print (hits1)
    #print (atbats1)
    #print (walks1)
    obp1 = (int(float(hits1)) + int(float(walks1))) / (int(float(atbats1)) + int(float(walks1)))
    formatobp1 = str(obp1)
    OBP1 = formatobp1[2:5]
    #print (OBP1)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[0, 'Obp'] = OBP1
    df.to_csv("lillies.csv", index=False)
def lillies2obp():
    global obp2
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
            if index == 2:
                walks2 =(row[4])
    #print (hits2)
    #print (atbats2)
    #print (walks2)
    obp2 = (int(float(hits2)) + int(float(walks2))) / (int(float(atbats2)) + int(float(walks2)))
    formatobp2 = str(obp2)
    OBP2 = formatobp2[2:5]
    #print (OBP2)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[1, 'Obp'] = OBP2
    df.to_csv("lillies.csv", index=False)
def lillies3obp():
    global obp3
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
            if index == 3:
                walks3 =(row[4])
    #print (hits3)
    #print (atbats3)
    #print (walks3)
    obp3 = (int(float(hits3)) + int(float(walks3))) / (int(float(atbats3)) + int(float(walks3)))
    formatobp3 = str(obp3)
    OBP3 = formatobp3[2:5]
    #print (OBP3)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[2, 'Obp'] = OBP3
    df.to_csv("lillies.csv", index=False)
def lillies4obp():
    global obp4
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
            if index == 4:
                walks4 =(row[4])
    #print (hits4)
    #print (atbats4)
    #print (walks4)
    obp4 = (int(float(hits4)) + int(float(walks4))) / (int(float(atbats4)) + int(float(walks4)))
    formatobp4 = str(obp4)
    OBP4 = formatobp4[2:5]
    #print (OBP4)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[3, 'Obp'] = OBP4
    df.to_csv("lillies.csv", index=False)
def lillies5obp():
    global obp5
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
            if index == 5:
                walks5 =(row[4])
    #print (hits5)
    #print (atbats5)
    #print (walks5)
    obp5 = (int(float(hits5)) + int(float(walks5))) / (int(float(atbats5)) + int(float(walks5)))
    formatobp5 = str(obp5)
    OBP5 = formatobp5[2:5]
    #print (OBP5)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[4, 'Obp'] = OBP5
    df.to_csv("lillies.csv", index=False)
def lillies6obp():
    global obp6
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
            if index == 6:
                walks6 =(row[4])
    #print (hits6)
    #print (atbats6)
    #print (walks6)
    obp6 = (int(float(hits6)) + int(float(walks6))) / (int(float(atbats6)) + int(float(walks6)))
    formatobp6 = str(obp6)
    OBP6 = formatobp6[2:5]
    #print (OBP6)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[5, 'Obp'] = OBP6
    df.to_csv("lillies.csv", index=False)
def lillies7obp():
    global obp7
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
            if index == 7:
                walks7 =(row[4])
    #print (hits7)
    #print (atbats7)
    #print (walks7)
    obp7 = (int(float(hits7)) + int(float(walks7))) / (int(float(atbats7)) + int(float(walks7)))
    formatobp7 = str(obp7)
    OBP7 = formatobp7[2:5]
    #print (OBP7)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[6, 'Obp'] = OBP7
    df.to_csv("lillies.csv", index=False)
def lillies8obp():
    global obp8
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
            if index == 8:
                walks8 =(row[4])
    #print (hits8)
    #print (atbats8)
    #print (walks8)
    obp8 = (int(float(hits8)) + int(float(walks8))) / (int(float(atbats8)) + int(float(walks8)))
    formatobp8 = str(obp8)
    OBP8 = formatobp8[2:5]
    #print (OBP8)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[7, 'Obp'] = OBP8
    df.to_csv("lillies.csv", index=False)
def lillies9obp():
    global obp9
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
            if index == 9:
                walks9 =(row[4])
    #print (hits9)
    #print (atbats9)
    #print (walks9)
    obp9 = (int(float(hits9)) + int(float(walks9))) / (int(float(atbats9)) + int(float(walks9)))
    formatobp9 = str(obp9)
    OBP9 = formatobp9[2:5]
    #print (OBP9)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[8, 'Obp'] = OBP9
    df.to_csv("lillies.csv", index=False)
def lillies1slg():
    global slg1
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                singles1 =(row[5])
            if index == 1:
                doubles1 =(row[6])
            if index == 1:
                triples1 =(row[7])
            if index == 1:
                hrs1 =(row[3])
            if index == 1:
                atbats1 =(row[2])
    #print (singles1)
    #print (doubles1)
    #print (triples1)
    #print (hrs1)
    #print (atbats1)
    slg1 = ((int(float(singles1))) + (int(float(doubles1))*2) + (int(float(triples1))*3) + (int(float(hrs1))*4)) / int(float(atbats1))
    formatobp1 = str(slg1)
    SLG1 = formatobp1[2:5]
    #print (SLG1)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[0, 'Slg'] = SLG1
    df.to_csv("lillies.csv", index=False)
def lillies2slg():
    global slg2
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                singles2 =(row[5])
            if index == 2:
                doubles2 =(row[6])
            if index == 2:
                triples2 =(row[7])
            if index == 2:
                hrs2 =(row[3])
            if index == 2:
                atbats2 =(row[2])
    #print (singles2)
    #print (doubles2)
    #print (triples2)
    #print (hrs2)
    #print (atbats2)
    slg2 = ((int(float(singles2))) + (int(float(doubles2))*2) + (int(float(triples2))*3) + (int(float(hrs2))*4)) / int(float(atbats2))
    formatobp2 = str(slg2)
    SLG2 = formatobp2[2:5]
    #print (SLG2)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[1, 'Slg'] = SLG2
    df.to_csv("lillies.csv", index=False)
def lillies3slg():
    global slg3
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                singles3 =(row[5])
            if index == 3:
                doubles3 =(row[6])
            if index == 3:
                triples3 =(row[7])
            if index == 3:
                hrs3 =(row[3])
            if index == 3:
                atbats3 =(row[2])
    #print (singles3)
    #print (doubles3)
    #print (triples3)
    #print (hrs3)
    #print (atbats3)
    slg3 = ((int(float(singles3))) + (int(float(doubles3))*2) + (int(float(triples3))*3) + (int(float(hrs3))*4)) / int(float(atbats3))
    formatobp3 = str(slg3)
    SLG3 = formatobp3[2:5]
    #print (SLG3)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[2, 'Slg'] = SLG3
    df.to_csv("lillies.csv", index=False)
def lillies4slg():
    global slg4
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                singles4 =(row[5])
            if index == 4:
                doubles4 =(row[6])
            if index == 4:
                triples4 =(row[7])
            if index == 4:
                hrs4 =(row[3])
            if index == 4:
                atbats4 =(row[2])
    #print (singles4)
    #print (doubles4)
    #print (triples4)
    #print (hrs4)
    #print (atbats4)
    slg4 = ((int(float(singles4))) + (int(float(doubles4))*2) + (int(float(triples4))*3) + (int(float(hrs4))*4)) / int(float(atbats4))
    formatobp4 = str(slg4)
    SLG4 = formatobp4[2:5]
    #print (SLG4)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[3, 'Slg'] = SLG4
    df.to_csv("lillies.csv", index=False)
def lillies5slg():
    global slg5
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                singles5 =(row[5])
            if index == 5:
                doubles5 =(row[6])
            if index == 5:
                triples5 =(row[7])
            if index == 5:
                hrs5 =(row[3])
            if index == 5:
                atbats5 =(row[2])
    #print (singles5)
    #print (doubles5)
    #print (triples5)
    #print (hrs5)
    #print (atbats5)
    slg5 = ((int(float(singles5))) + (int(float(doubles5))*2) + (int(float(triples5))*3) + (int(float(hrs5))*4)) / int(float(atbats5))
    formatobp5 = str(slg5)
    SLG5 = formatobp5[2:5]
    #print (SLG5)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[4, 'Slg'] = SLG5
    df.to_csv("lillies.csv", index=False)
def lillies6slg():
    global slg6
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                singles6 =(row[5])
            if index == 6:
                doubles6 =(row[6])
            if index == 6:
                triples6 =(row[7])
            if index == 6:
                hrs6 =(row[3])
            if index == 6:
                atbats6 =(row[2])
    #print (singles6)
    #print (doubles6)
    #print (triples6)
    #print (hrs6)
    #print (atbats6)
    slg6 = ((int(float(singles6))) + (int(float(doubles6))*2) + (int(float(triples6))*3) + (int(float(hrs6))*4)) / int(float(atbats6))
    formatobp6 = str(slg6)
    SLG6 = formatobp6[2:5]
    #print (SLG6)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[5, 'Slg'] = SLG6
    df.to_csv("lillies.csv", index=False)
def lillies7slg():
    global slg7
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                singles7 =(row[5])
            if index == 7:
                doubles7 =(row[6])
            if index == 7:
                triples7 =(row[7])
            if index == 7:
                hrs7 =(row[3])
            if index == 7:
                atbats7 =(row[2])
    #print (singles7)
    #print (doubles7)
    #print (triples7)
    #print (hrs7)
    #print (atbats7)
    slg7 = ((int(float(singles7))) + (int(float(doubles7))*2) + (int(float(triples7))*3) + (int(float(hrs7))*4)) / int(float(atbats7))
    formatobp7 = str(slg7)
    SLG7 = formatobp7[2:5]
    #print (SLG7)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[6, 'Slg'] = SLG7
    df.to_csv("lillies.csv", index=False)
def lillies8slg():
    global slg8
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                singles8 =(row[5])
            if index == 8:
                doubles8 =(row[6])
            if index == 8:
                triples8 =(row[7])
            if index == 8:
                hrs8 =(row[3])
            if index == 8:
                atbats8 =(row[2])
    #print (singles8)
    #print (doubles8)
    #print (triples8)
    #print (hrs8)
    #print (atbats8)
    slg8 = ((int(float(singles8))) + (int(float(doubles8))*2) + (int(float(triples8))*3) + (int(float(hrs8))*4)) / int(float(atbats8))
    formatobp8 = str(slg8)
    SLG8 = formatobp8[2:5]
    #print (SLG8)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[7, 'Slg'] = SLG8
    df.to_csv("lillies.csv", index=False)
def lillies9slg():
    global slg9
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                singles9 =(row[5])
            if index == 9:
                doubles9 =(row[6])
            if index == 9:
                triples9 =(row[7])
            if index == 9:
                hrs9 =(row[3])
            if index == 9:
                atbats9 =(row[2])
    #print (singles9)
    #print (doubles9)
    #print (triples9)
    #print (hrs9)
    #print (atbats9)
    slg9 = ((int(float(singles9))) + (int(float(doubles9))*2) + (int(float(triples9))*3) + (int(float(hrs9))*4)) / int(float(atbats9))
    formatobp9 = str(slg9)
    SLG9 = formatobp9[2:5]
    #print (SLG9)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[8, 'Slg'] = SLG9
    df.to_csv("lillies.csv", index=False)
def lillies1ops():
    ops1 = obp1 + slg1
    formatops1 = str(ops1)
    OPS1 = formatops1[0:5]
    #print (OPS1)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[0, 'Ops'] = float(OPS1)
    df.to_csv("lillies.csv", index=False)
def lillies2ops():
    ops2 = obp2 + slg2
    formatops2 = str(ops2)
    OPS2 = formatops2[0:5]
    #print (OPS2)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[1, 'Ops'] = float(OPS2)
    df.to_csv("lillies.csv", index=False)
def lillies3ops():
    ops3 = obp3 + slg3
    formatops3 = str(ops3)
    OPS3 = formatops3[0:5]
    #print (OPS3)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[2, 'Ops'] = float(OPS3)
    df.to_csv("lillies.csv", index=False)
def lillies4ops():
    ops4 = obp4 + slg4
    formatops4 = str(ops4)
    OPS4 = formatops4[0:5]
    #print (OPS4)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[3, 'Ops'] = float(OPS4)
    df.to_csv("lillies.csv", index=False)
def lillies5ops():
    ops5 = obp5 + slg5
    formatops5 = str(ops5)
    OPS5 = formatops5[0:5]
    #print (OPS5)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[4, 'Ops'] = float(OPS5)
    df.to_csv("lillies.csv", index=False)
def lillies6ops():
    ops6 = obp6 + slg6
    formatops6 = str(ops6)
    OPS6 = formatops6[0:5]
    #print (OPS6)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[5, 'Ops'] = float(OPS6)
    df.to_csv("lillies.csv", index=False)
def lillies7ops():
    ops7 = obp7 + slg7
    formatops7 = str(ops7)
    OPS7 = formatops7[0:5]
    #print (OPS7)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[6, 'Ops'] = float(OPS7)
    df.to_csv("lillies.csv", index=False)
def lillies8ops():
    ops8 = obp8 + slg8
    formatops8 = str(ops8)
    OPS8 = formatops8[0:5]
    #print (OPS8)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[7, 'Ops'] = float(OPS8)
    df.to_csv("lillies.csv", index=False)
def lillies9ops():
    ops9 = obp9 + slg9
    formatops9 = str(ops9)
    OPS9 = formatops9[0:5]
    #print (OPS9)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[8, 'Ops'] = float(OPS9)
    df.to_csv("lillies.csv", index=False)
def sheet41baa():
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
    #print (hits1)
    #print (atbats1)
    baa1 = int(float(hits1)) / int(float(atbats1))
    formatbaa1 = str(baa1)
    avg1 = formatbaa1[2:5]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[0, 'Ba'] = avg1
    df.to_csv("sheet4.csv", index=False)
def sheet42baa():
    import csv
    with open('sheet4.csv') as test2:
        csv_reader = csv.reader(test2)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
    #print (hits2)
    #print (atbats2)
    baa2 = int(float(hits2)) / int(float(atbats2))
    formatbaa2 = str(baa2)
    avg2 = formatbaa2[2:5]
    #print (avg2)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[1, 'Ba'] = avg2
    df.to_csv("sheet4.csv", index=False)
def sheet43baa():
    import csv
    with open('sheet4.csv') as test3:
        csv_reader = csv.reader(test3)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
    #print (hits3)
    #print (atbats3)
    baa3 = int(float(hits3)) / int(float(atbats3))
    formatbaa3 = str(baa3)
    avg3 = formatbaa3[2:5]
    #print (avg3)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[2, 'Ba'] = avg3
    df.to_csv("sheet4.csv", index=False)
def sheet44baa():
    import csv
    with open('sheet4.csv') as test4:
        csv_reader = csv.reader(test4)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
    #print (hits4)
    #print (atbats4)
    baa4 = int(float(hits4)) / int(float(atbats4))
    formatbaa4 = str(baa4)
    avg4 = formatbaa4[2:5]
    #print (avg4)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[3, 'Ba'] = avg4
    df.to_csv("sheet4.csv", index=False)
def sheet45baa():
    import csv
    with open('sheet4.csv') as test5:
        csv_reader = csv.reader(test5)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
    #print (hits5)
    #print (atbats5)
    baa5 = int(float(hits5)) / int(float(atbats5))
    formatbaa5 = str(baa5)
    avg5 = formatbaa5[2:5]
    #print (avg5)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[4, 'Ba'] = avg5
    df.to_csv("sheet4.csv", index=False)
def sheet46baa():
    import csv
    with open('sheet4.csv') as test6:
        csv_reader = csv.reader(test6)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
    #print (hits6)
    #print (atbats6)
    baa6 = int(float(hits6)) / int(float(atbats6))
    formatbaa6 = str(baa6)
    avg6 = formatbaa6[2:5]
    #print (avg6)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[5, 'Ba'] = avg6
    df.to_csv("sheet4.csv", index=False)
def sheet47baa():
    import csv
    with open('sheet4.csv') as test7:
        csv_reader = csv.reader(test7)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
    #print (hits7)
    #print (atbats7)
    baa7 = int(float(hits7)) / int(float(atbats7))
    formatbaa7 = str(baa7)
    avg7 = formatbaa7[2:5]
    #print (avg7)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[6, 'Ba'] = avg7
    df.to_csv("sheet4.csv", index=False)
def sheet48baa():
    import csv
    with open('sheet4.csv') as test8:
        csv_reader = csv.reader(test8)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
    #print (hits8)
    #print (atbats8)
    baa8 = int(float(hits8)) / int(float(atbats8))
    formatbaa8 = str(baa8)
    avg8 = formatbaa8[2:5]
    #print (avg8)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[7, 'Ba'] = avg8
    df.to_csv("sheet4.csv", index=False)
def sheet49baa():
    import csv
    with open('sheet4.csv') as test9:
        csv_reader = csv.reader(test9)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
    #print (hits9)
    #print (atbats9)
    baa9 = int(float(hits9)) / int(float(atbats9))
    formatbaa9 = str(baa9)
    avg9 = formatbaa9[2:5]
    #print (avg9)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[8, 'Ba'] = avg9
    df.to_csv("sheet4.csv", index=False)
def sheet41obp():
    global obp1
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
            if index == 1:
                walks1 =(row[4])
    #print (hits1)
    #print (atbats1)
    #print (walks1)
    obp1 = (int(float(hits1)) + int(float(walks1))) / (int(float(atbats1)) + int(float(walks1)))
    formatobp1 = str(obp1)
    OBP1 = formatobp1[2:5]
    #print (OBP1)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[0, 'Obp'] = OBP1
    df.to_csv("sheet4.csv", index=False)
def sheet42obp():
    global obp2
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
            if index == 2:
                walks2 =(row[4])
    #print (hits2)
    #print (atbats2)
    #print (walks2)
    obp2 = (int(float(hits2)) + int(float(walks2))) / (int(float(atbats2)) + int(float(walks2)))
    formatobp2 = str(obp2)
    OBP2 = formatobp2[2:5]
    #print (OBP2)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[1, 'Obp'] = OBP2
    df.to_csv("sheet4.csv", index=False)
def sheet43obp():
    global obp3
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
            if index == 3:
                walks3 =(row[4])
    #print (hits3)
    #print (atbats3)
    #print (walks3)
    obp3 = (int(float(hits3)) + int(float(walks3))) / (int(float(atbats3)) + int(float(walks3)))
    formatobp3 = str(obp3)
    OBP3 = formatobp3[2:5]
    #print (OBP3)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[2, 'Obp'] = OBP3
    df.to_csv("sheet4.csv", index=False)
def sheet44obp():
    global obp4
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
            if index == 4:
                walks4 =(row[4])
    #print (hits4)
    #print (atbats4)
    #print (walks4)
    obp4 = (int(float(hits4)) + int(float(walks4))) / (int(float(atbats4)) + int(float(walks4)))
    formatobp4 = str(obp4)
    OBP4 = formatobp4[2:5]
    #print (OBP4)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[3, 'Obp'] = OBP4
    df.to_csv("sheet4.csv", index=False)
def sheet45obp():
    global obp5
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
            if index == 5:
                walks5 =(row[4])
    #print (hits5)
    #print (atbats5)
    #print (walks5)
    obp5 = (int(float(hits5)) + int(float(walks5))) / (int(float(atbats5)) + int(float(walks5)))
    formatobp5 = str(obp5)
    OBP5 = formatobp5[2:5]
    #print (OBP5)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[4, 'Obp'] = OBP5
    df.to_csv("sheet4.csv", index=False)
def sheet46obp():
    global obp6
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
            if index == 6:
                walks6 =(row[4])
    #print (hits6)
    #print (atbats6)
    #print (walks6)
    obp6 = (int(float(hits6)) + int(float(walks6))) / (int(float(atbats6)) + int(float(walks6)))
    formatobp6 = str(obp6)
    OBP6 = formatobp6[2:5]
    #print (OBP6)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[5, 'Obp'] = OBP6
    df.to_csv("sheet4.csv", index=False)
def sheet47obp():
    global obp7
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
            if index == 7:
                walks7 =(row[4])
    #print (hits7)
    #print (atbats7)
    #print (walks7)
    obp7 = (int(float(hits7)) + int(float(walks7))) / (int(float(atbats7)) + int(float(walks7)))
    formatobp7 = str(obp7)
    OBP7 = formatobp7[2:5]
    #print (OBP7)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[6, 'Obp'] = OBP7
    df.to_csv("sheet4.csv", index=False)
def sheet48obp():
    global obp8
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
            if index == 8:
                walks8 =(row[4])
    #print (hits8)
    #print (atbats8)
    #print (walks8)
    obp8 = (int(float(hits8)) + int(float(walks8))) / (int(float(atbats8)) + int(float(walks8)))
    formatobp8 = str(obp8)
    OBP8 = formatobp8[2:5]
    #print (OBP8)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[7, 'Obp'] = OBP8
    df.to_csv("sheet4.csv", index=False)
def sheet49obp():
    global obp9
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
            if index == 9:
                walks9 =(row[4])
    #print (hits9)
    #print (atbats9)
    #print (walks9)
    obp9 = (int(float(hits9)) + int(float(walks9))) / (int(float(atbats9)) + int(float(walks9)))
    formatobp9 = str(obp9)
    OBP9 = formatobp9[2:5]
    #print (OBP9)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[8, 'Obp'] = OBP9
    df.to_csv("sheet4.csv", index=False)
def sheet41slg():
    global slg1
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                singles1 =(row[5])
            if index == 1:
                doubles1 =(row[6])
            if index == 1:
                triples1 =(row[7])
            if index == 1:
                hrs1 =(row[3])
            if index == 1:
                atbats1 =(row[2])
    #print (singles1)
    #print (doubles1)
    #print (triples1)
    #print (hrs1)
    #print (atbats1)
    slg1 = ((int(float(singles1))) + (int(float(doubles1))*2) + (int(float(triples1))*3) + (int(float(hrs1))*4)) / int(float(atbats1))
    formatobp1 = str(slg1)
    SLG1 = formatobp1[2:5]
    #print (SLG1)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[0, 'Slg'] = SLG1
    df.to_csv("sheet4.csv", index=False)
def sheet42slg():
    global slg2
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                singles2 =(row[5])
            if index == 2:
                doubles2 =(row[6])
            if index == 2:
                triples2 =(row[7])
            if index == 2:
                hrs2 =(row[3])
            if index == 2:
                atbats2 =(row[2])
    #print (singles2)
    #print (doubles2)
    #print (triples2)
    #print (hrs2)
    #print (atbats2)
    slg2 = ((int(float(singles2))) + (int(float(doubles2))*2) + (int(float(triples2))*3) + (int(float(hrs2))*4)) / int(float(atbats2))
    formatobp2 = str(slg2)
    SLG2 = formatobp2[2:5]
    #print (SLG2)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[1, 'Slg'] = SLG2
    df.to_csv("sheet4.csv", index=False)
def sheet43slg():
    global slg3
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                singles3 =(row[5])
            if index == 3:
                doubles3 =(row[6])
            if index == 3:
                triples3 =(row[7])
            if index == 3:
                hrs3 =(row[3])
            if index == 3:
                atbats3 =(row[2])
    #print (singles3)
    #print (doubles3)
    #print (triples3)
    #print (hrs3)
    #print (atbats3)
    slg3 = ((int(float(singles3))) + (int(float(doubles3))*2) + (int(float(triples3))*3) + (int(float(hrs3))*4)) / int(float(atbats3))
    formatobp3 = str(slg3)
    SLG3 = formatobp3[2:5]
    #print (SLG3)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[2, 'Slg'] = SLG3
    df.to_csv("sheet4.csv", index=False)
def sheet44slg():
    global slg4
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                singles4 =(row[5])
            if index == 4:
                doubles4 =(row[6])
            if index == 4:
                triples4 =(row[7])
            if index == 4:
                hrs4 =(row[3])
            if index == 4:
                atbats4 =(row[2])
    #print (singles4)
    #print (doubles4)
    #print (triples4)
    #print (hrs4)
    #print (atbats4)
    slg4 = ((int(float(singles4))) + (int(float(doubles4))*2) + (int(float(triples4))*3) + (int(float(hrs4))*4)) / int(float(atbats4))
    formatobp4 = str(slg4)
    SLG4 = formatobp4[2:5]
    #print (SLG4)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[3, 'Slg'] = SLG4
    df.to_csv("sheet4.csv", index=False)
def sheet45slg():
    global slg5
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                singles5 =(row[5])
            if index == 5:
                doubles5 =(row[6])
            if index == 5:
                triples5 =(row[7])
            if index == 5:
                hrs5 =(row[3])
            if index == 5:
                atbats5 =(row[2])
    #print (singles5)
    #print (doubles5)
    #print (triples5)
    #print (hrs5)
    #print (atbats5)
    slg5 = ((int(float(singles5))) + (int(float(doubles5))*2) + (int(float(triples5))*3) + (int(float(hrs5))*4)) / int(float(atbats5))
    formatobp5 = str(slg5)
    SLG5 = formatobp5[2:5]
    #print (SLG5)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[4, 'Slg'] = SLG5
    df.to_csv("sheet4.csv", index=False)
def sheet46slg():
    global slg6
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                singles6 =(row[5])
            if index == 6:
                doubles6 =(row[6])
            if index == 6:
                triples6 =(row[7])
            if index == 6:
                hrs6 =(row[3])
            if index == 6:
                atbats6 =(row[2])
    #print (singles6)
    #print (doubles6)
    #print (triples6)
    #print (hrs6)
    #print (atbats6)
    slg6 = ((int(float(singles6))) + (int(float(doubles6))*2) + (int(float(triples6))*3) + (int(float(hrs6))*4)) / int(float(atbats6))
    formatobp6 = str(slg6)
    SLG6 = formatobp6[2:5]
    #print (SLG6)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[5, 'Slg'] = SLG6
    df.to_csv("sheet4.csv", index=False)
def sheet47slg():
    global slg7
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                singles7 =(row[5])
            if index == 7:
                doubles7 =(row[6])
            if index == 7:
                triples7 =(row[7])
            if index == 7:
                hrs7 =(row[3])
            if index == 7:
                atbats7 =(row[2])
    #print (singles7)
    #print (doubles7)
    #print (triples7)
    #print (hrs7)
    #print (atbats7)
    slg7 = ((int(float(singles7))) + (int(float(doubles7))*2) + (int(float(triples7))*3) + (int(float(hrs7))*4)) / int(float(atbats7))
    formatobp7 = str(slg7)
    SLG7 = formatobp7[2:5]
    #print (SLG7)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[6, 'Slg'] = SLG7
    df.to_csv("sheet4.csv", index=False)
def sheet48slg():
    global slg8
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                singles8 =(row[5])
            if index == 8:
                doubles8 =(row[6])
            if index == 8:
                triples8 =(row[7])
            if index == 8:
                hrs8 =(row[3])
            if index == 8:
                atbats8 =(row[2])
    #print (singles8)
    #print (doubles8)
    #print (triples8)
    #print (hrs8)
    #print (atbats8)
    slg8 = ((int(float(singles8))) + (int(float(doubles8))*2) + (int(float(triples8))*3) + (int(float(hrs8))*4)) / int(float(atbats8))
    formatobp8 = str(slg8)
    SLG8 = formatobp8[2:5]
    #print (SLG8)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[7, 'Slg'] = SLG8
    df.to_csv("sheet4.csv", index=False)
def sheet49slg():
    global slg9
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                singles9 =(row[5])
            if index == 9:
                doubles9 =(row[6])
            if index == 9:
                triples9 =(row[7])
            if index == 9:
                hrs9 =(row[3])
            if index == 9:
                atbats9 =(row[2])
    #print (singles9)
    #print (doubles9)
    #print (triples9)
    #print (hrs9)
    #print (atbats9)
    slg9 = ((int(float(singles9))) + (int(float(doubles9))*2) + (int(float(triples9))*3) + (int(float(hrs9))*4)) / int(float(atbats9))
    formatobp9 = str(slg9)
    SLG9 = formatobp9[2:5]
    #print (SLG9)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[8, 'Slg'] = SLG9
    df.to_csv("sheet4.csv", index=False)
def sheet41ops():
    ops1 = obp1 + slg1
    formatops1 = str(ops1)
    OPS1 = formatops1[0:5]
    #print (OPS1)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[0, 'Ops'] = float(OPS1)
    df.to_csv("sheet4.csv", index=False)
def sheet42ops():
    ops2 = obp2 + slg2
    formatops2 = str(ops2)
    OPS2 = formatops2[0:5]
    #print (OPS2)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[1, 'Ops'] = float(OPS2)
    df.to_csv("sheet4.csv", index=False)
def sheet43ops():
    ops3 = obp3 + slg3
    formatops3 = str(ops3)
    OPS3 = formatops3[0:5]
    #print (OPS3)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[2, 'Ops'] = float(OPS3)
    df.to_csv("sheet4.csv", index=False)
def sheet44ops():
    ops4 = obp4 + slg4
    formatops4 = str(ops4)
    OPS4 = formatops4[0:5]
    #print (OPS4)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[3, 'Ops'] = float(OPS4)
    df.to_csv("sheet4.csv", index=False)
def sheet45ops():
    ops5 = obp5 + slg5
    formatops5 = str(ops5)
    OPS5 = formatops5[0:5]
    #print (OPS5)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[4, 'Ops'] = float(OPS5)
    df.to_csv("sheet4.csv", index=False)
def sheet46ops():
    ops6 = obp6 + slg6
    formatops6 = str(ops6)
    OPS6 = formatops6[0:5]
    #print (OPS6)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[5, 'Ops'] = float(OPS6)
    df.to_csv("sheet4.csv", index=False)
def sheet47ops():
    ops7 = obp7 + slg7
    formatops7 = str(ops7)
    OPS7 = formatops7[0:5]
    #print (OPS7)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[6, 'Ops'] = float(OPS7)
    df.to_csv("sheet4.csv", index=False)
def sheet48ops():
    ops8 = obp8 + slg8
    formatops8 = str(ops8)
    OPS8 = formatops8[0:5]
    #print (OPS8)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[7, 'Ops'] = float(OPS8)
    df.to_csv("sheet4.csv", index=False)
def sheet49ops():
    ops9 = obp9 + slg9
    formatops9 = str(ops9)
    OPS9 = formatops9[0:5]
    #print (OPS9)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[8, 'Ops'] = float(OPS9)
    df.to_csv("sheet4.csv", index=False)
def sesames1baa():
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
    #print (hits1)
    #print (atbats1)
    baa1 = int(float(hits1)) / int(float(atbats1))
    formatbaa1 = str(baa1)
    avg1 = formatbaa1[2:5]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[0, 'Ba'] = avg1
    df.to_csv("sesames.csv", index=False)
def sesames2baa():
    import csv
    with open('sesames.csv') as test2:
        csv_reader = csv.reader(test2)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
    #print (hits2)
    #print (atbats2)
    baa2 = int(float(hits2)) / int(float(atbats2))
    formatbaa2 = str(baa2)
    avg2 = formatbaa2[2:5]
    #print (avg2)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[1, 'Ba'] = avg2
    df.to_csv("sesames.csv", index=False)
def sesames3baa():
    import csv
    with open('sesames.csv') as test3:
        csv_reader = csv.reader(test3)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
    #print (hits3)
    #print (atbats3)
    baa3 = int(float(hits3)) / int(float(atbats3))
    formatbaa3 = str(baa3)
    avg3 = formatbaa3[2:5]
    #print (avg3)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[2, 'Ba'] = avg3
    df.to_csv("sesames.csv", index=False)
def sesames4baa():
    import csv
    with open('sesames.csv') as test4:
        csv_reader = csv.reader(test4)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
    #print (hits4)
    #print (atbats4)
    baa4 = int(float(hits4)) / int(float(atbats4))
    formatbaa4 = str(baa4)
    avg4 = formatbaa4[2:5]
    #print (avg4)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[3, 'Ba'] = avg4
    df.to_csv("sesames.csv", index=False)
def sesames5baa():
    import csv
    with open('sesames.csv') as test5:
        csv_reader = csv.reader(test5)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
    #print (hits5)
    #print (atbats5)
    baa5 = int(float(hits5)) / int(float(atbats5))
    formatbaa5 = str(baa5)
    avg5 = formatbaa5[2:5]
    #print (avg5)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[4, 'Ba'] = avg5
    df.to_csv("sesames.csv", index=False)
def sesames6baa():
    import csv
    with open('sesames.csv') as test6:
        csv_reader = csv.reader(test6)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
    #print (hits6)
    #print (atbats6)
    baa6 = int(float(hits6)) / int(float(atbats6))
    formatbaa6 = str(baa6)
    avg6 = formatbaa6[2:5]
    #print (avg6)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[5, 'Ba'] = avg6
    df.to_csv("sesames.csv", index=False)
def sesames7baa():
    import csv
    with open('sesames.csv') as test7:
        csv_reader = csv.reader(test7)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
    #print (hits7)
    #print (atbats7)
    baa7 = int(float(hits7)) / int(float(atbats7))
    formatbaa7 = str(baa7)
    avg7 = formatbaa7[2:5]
    #print (avg7)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[6, 'Ba'] = avg7
    df.to_csv("sesames.csv", index=False)
def sesames8baa():
    import csv
    with open('sesames.csv') as test8:
        csv_reader = csv.reader(test8)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
    #print (hits8)
    #print (atbats8)
    baa8 = int(float(hits8)) / int(float(atbats8))
    formatbaa8 = str(baa8)
    avg8 = formatbaa8[2:5]
    #print (avg8)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[7, 'Ba'] = avg8
    df.to_csv("sesames.csv", index=False)
def sesames9baa():
    import csv
    with open('sesames.csv') as test9:
        csv_reader = csv.reader(test9)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
    #print (hits9)
    #print (atbats9)
    baa9 = int(float(hits9)) / int(float(atbats9))
    formatbaa9 = str(baa9)
    avg9 = formatbaa9[2:5]
    #print (avg9)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[8, 'Ba'] = avg9
    df.to_csv("sesames.csv", index=False)
def sesames1obp():
    global obp1
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
            if index == 1:
                walks1 =(row[4])
    #print (hits1)
    #print (atbats1)
    #print (walks1)
    obp1 = (int(float(hits1)) + int(float(walks1))) / (int(float(atbats1)) + int(float(walks1)))
    formatobp1 = str(obp1)
    OBP1 = formatobp1[2:5]
    #print (OBP1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[0, 'Obp'] = OBP1
    df.to_csv("sesames.csv", index=False)
def sesames2obp():
    global obp2
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
            if index == 2:
                walks2 =(row[4])
    #print (hits2)
    #print (atbats2)
    #print (walks2)
    obp2 = (int(float(hits2)) + int(float(walks2))) / (int(float(atbats2)) + int(float(walks2)))
    formatobp2 = str(obp2)
    OBP2 = formatobp2[2:5]
    #print (OBP2)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[1, 'Obp'] = OBP2
    df.to_csv("sesames.csv", index=False)
def sesames3obp():
    global obp3
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
            if index == 3:
                walks3 =(row[4])
    #print (hits3)
    #print (atbats3)
    #print (walks3)
    obp3 = (int(float(hits3)) + int(float(walks3))) / (int(float(atbats3)) + int(float(walks3)))
    formatobp3 = str(obp3)
    OBP3 = formatobp3[2:5]
    #print (OBP3)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[2, 'Obp'] = OBP3
    df.to_csv("sesames.csv", index=False)
def sesames4obp():
    global obp4
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
            if index == 4:
                walks4 =(row[4])
    #print (hits4)
    #print (atbats4)
    #print (walks4)
    obp4 = (int(float(hits4)) + int(float(walks4))) / (int(float(atbats4)) + int(float(walks4)))
    formatobp4 = str(obp4)
    OBP4 = formatobp4[2:5]
    #print (OBP4)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[3, 'Obp'] = OBP4
    df.to_csv("sesames.csv", index=False)
def sesames5obp():
    global obp5
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
            if index == 5:
                walks5 =(row[4])
    #print (hits5)
    #print (atbats5)
    #print (walks5)
    obp5 = (int(float(hits5)) + int(float(walks5))) / (int(float(atbats5)) + int(float(walks5)))
    formatobp5 = str(obp5)
    OBP5 = formatobp5[2:5]
    #print (OBP5)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[4, 'Obp'] = OBP5
    df.to_csv("sesames.csv", index=False)
def sesames6obp():
    global obp6
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
            if index == 6:
                walks6 =(row[4])
    #print (hits6)
    #print (atbats6)
    #print (walks6)
    obp6 = (int(float(hits6)) + int(float(walks6))) / (int(float(atbats6)) + int(float(walks6)))
    formatobp6 = str(obp6)
    OBP6 = formatobp6[2:5]
    #print (OBP6)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[5, 'Obp'] = OBP6
    df.to_csv("sesames.csv", index=False)
def sesames7obp():
    global obp7
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
            if index == 7:
                walks7 =(row[4])
    #print (hits7)
    #print (atbats7)
    #print (walks7)
    obp7 = (int(float(hits7)) + int(float(walks7))) / (int(float(atbats7)) + int(float(walks7)))
    formatobp7 = str(obp7)
    OBP7 = formatobp7[2:5]
    #print (OBP7)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[6, 'Obp'] = OBP7
    df.to_csv("sesames.csv", index=False)
def sesames8obp():
    global obp8
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
            if index == 8:
                walks8 =(row[4])
    #print (hits8)
    #print (atbats8)
    #print (walks8)
    obp8 = (int(float(hits8)) + int(float(walks8))) / (int(float(atbats8)) + int(float(walks8)))
    formatobp8 = str(obp8)
    OBP8 = formatobp8[2:5]
    #print (OBP8)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[7, 'Obp'] = OBP8
    df.to_csv("sesames.csv", index=False)
def sesames9obp():
    global obp9
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
            if index == 9:
                walks9 =(row[4])
    #print (hits9)
    #print (atbats9)
    #print (walks9)
    obp9 = (int(float(hits9)) + int(float(walks9))) / (int(float(atbats9)) + int(float(walks9)))
    formatobp9 = str(obp9)
    OBP9 = formatobp9[2:5]
    #print (OBP9)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[8, 'Obp'] = OBP9
    df.to_csv("sesames.csv", index=False)
def sesames1slg():
    global slg1
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                singles1 =(row[5])
            if index == 1:
                doubles1 =(row[6])
            if index == 1:
                triples1 =(row[7])
            if index == 1:
                hrs1 =(row[3])
            if index == 1:
                atbats1 =(row[2])
    #print (singles1)
    #print (doubles1)
    #print (triples1)
    #print (hrs1)
    #print (atbats1)
    slg1 = ((int(float(singles1))) + (int(float(doubles1))*2) + (int(float(triples1))*3) + (int(float(hrs1))*4)) / int(float(atbats1))
    formatobp1 = str(slg1)
    SLG1 = formatobp1[2:5]
    #print (SLG1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[0, 'Slg'] = SLG1
    df.to_csv("sesames.csv", index=False)
def sesames2slg():
    global slg2
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                singles2 =(row[5])
            if index == 2:
                doubles2 =(row[6])
            if index == 2:
                triples2 =(row[7])
            if index == 2:
                hrs2 =(row[3])
            if index == 2:
                atbats2 =(row[2])
    #print (singles2)
    #print (doubles2)
    #print (triples2)
    #print (hrs2)
    #print (atbats2)
    slg2 = ((int(float(singles2))) + (int(float(doubles2))*2) + (int(float(triples2))*3) + (int(float(hrs2))*4)) / int(float(atbats2))
    formatobp2 = str(slg2)
    SLG2 = formatobp2[2:5]
    #print (SLG2)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[1, 'Slg'] = SLG2
    df.to_csv("sesames.csv", index=False)
def sesames3slg():
    global slg3
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                singles3 =(row[5])
            if index == 3:
                doubles3 =(row[6])
            if index == 3:
                triples3 =(row[7])
            if index == 3:
                hrs3 =(row[3])
            if index == 3:
                atbats3 =(row[2])
    #print (singles3)
    #print (doubles3)
    #print (triples3)
    #print (hrs3)
    #print (atbats3)
    slg3 = ((int(float(singles3))) + (int(float(doubles3))*2) + (int(float(triples3))*3) + (int(float(hrs3))*4)) / int(float(atbats3))
    formatobp3 = str(slg3)
    SLG3 = formatobp3[2:5]
    #print (SLG3)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[2, 'Slg'] = SLG3
    df.to_csv("sesames.csv", index=False)
def sesames4slg():
    global slg4
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                singles4 =(row[5])
            if index == 4:
                doubles4 =(row[6])
            if index == 4:
                triples4 =(row[7])
            if index == 4:
                hrs4 =(row[3])
            if index == 4:
                atbats4 =(row[2])
    #print (singles4)
    #print (doubles4)
    #print (triples4)
    #print (hrs4)
    #print (atbats4)
    slg4 = ((int(float(singles4))) + (int(float(doubles4))*2) + (int(float(triples4))*3) + (int(float(hrs4))*4)) / int(float(atbats4))
    formatobp4 = str(slg4)
    SLG4 = formatobp4[2:5]
    #print (SLG4)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[3, 'Slg'] = SLG4
    df.to_csv("sesames.csv", index=False)
def sesames5slg():
    global slg5
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                singles5 =(row[5])
            if index == 5:
                doubles5 =(row[6])
            if index == 5:
                triples5 =(row[7])
            if index == 5:
                hrs5 =(row[3])
            if index == 5:
                atbats5 =(row[2])
    #print (singles5)
    #print (doubles5)
    #print (triples5)
    #print (hrs5)
    #print (atbats5)
    slg5 = ((int(float(singles5))) + (int(float(doubles5))*2) + (int(float(triples5))*3) + (int(float(hrs5))*4)) / int(float(atbats5))
    formatobp5 = str(slg5)
    SLG5 = formatobp5[2:5]
    #print (SLG5)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[4, 'Slg'] = SLG5
    df.to_csv("sesames.csv", index=False)
def sesames6slg():
    global slg6
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                singles6 =(row[5])
            if index == 6:
                doubles6 =(row[6])
            if index == 6:
                triples6 =(row[7])
            if index == 6:
                hrs6 =(row[3])
            if index == 6:
                atbats6 =(row[2])
    #print (singles6)
    #print (doubles6)
    #print (triples6)
    #print (hrs6)
    #print (atbats6)
    slg6 = ((int(float(singles6))) + (int(float(doubles6))*2) + (int(float(triples6))*3) + (int(float(hrs6))*4)) / int(float(atbats6))
    formatobp6 = str(slg6)
    SLG6 = formatobp6[2:5]
    #print (SLG6)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[5, 'Slg'] = SLG6
    df.to_csv("sesames.csv", index=False)
def sesames7slg():
    global slg7
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                singles7 =(row[5])
            if index == 7:
                doubles7 =(row[6])
            if index == 7:
                triples7 =(row[7])
            if index == 7:
                hrs7 =(row[3])
            if index == 7:
                atbats7 =(row[2])
    #print (singles7)
    #print (doubles7)
    #print (triples7)
    #print (hrs7)
    #print (atbats7)
    slg7 = ((int(float(singles7))) + (int(float(doubles7))*2) + (int(float(triples7))*3) + (int(float(hrs7))*4)) / int(float(atbats7))
    formatobp7 = str(slg7)
    SLG7 = formatobp7[2:5]
    #print (SLG7)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[6, 'Slg'] = SLG7
    df.to_csv("sesames.csv", index=False)
def sesames8slg():
    global slg8
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                singles8 =(row[5])
            if index == 8:
                doubles8 =(row[6])
            if index == 8:
                triples8 =(row[7])
            if index == 8:
                hrs8 =(row[3])
            if index == 8:
                atbats8 =(row[2])
    #print (singles8)
    #print (doubles8)
    #print (triples8)
    #print (hrs8)
    #print (atbats8)
    slg8 = ((int(float(singles8))) + (int(float(doubles8))*2) + (int(float(triples8))*3) + (int(float(hrs8))*4)) / int(float(atbats8))
    formatobp8 = str(slg8)
    SLG8 = formatobp8[2:5]
    #print (SLG8)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[7, 'Slg'] = SLG8
    df.to_csv("sesames.csv", index=False)
def sesames9slg():
    global slg9
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                singles9 =(row[5])
            if index == 9:
                doubles9 =(row[6])
            if index == 9:
                triples9 =(row[7])
            if index == 9:
                hrs9 =(row[3])
            if index == 9:
                atbats9 =(row[2])
    #print (singles9)
    #print (doubles9)
    #print (triples9)
    #print (hrs9)
    #print (atbats9)
    slg9 = ((int(float(singles9))) + (int(float(doubles9))*2) + (int(float(triples9))*3) + (int(float(hrs9))*4)) / int(float(atbats9))
    formatobp9 = str(slg9)
    SLG9 = formatobp9[2:5]
    #print (SLG9)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[8, 'Slg'] = SLG9
    df.to_csv("sesames.csv", index=False)
def sesames1ops():
    ops1 = obp1 + slg1
    formatops1 = str(ops1)
    OPS1 = formatops1[0:5]
    #print (OPS1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[0, 'Ops'] = float(OPS1)
    df.to_csv("sesames.csv", index=False)
def sesames2ops():
    ops2 = obp2 + slg2
    formatops2 = str(ops2)
    OPS2 = formatops2[0:5]
    #print (OPS2)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[1, 'Ops'] = float(OPS2)
    df.to_csv("sesames.csv", index=False)
def sesames3ops():
    ops3 = obp3 + slg3
    formatops3 = str(ops3)
    OPS3 = formatops3[0:5]
    #print (OPS3)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[2, 'Ops'] = float(OPS3)
    df.to_csv("sesames.csv", index=False)
def sesames4ops():
    ops4 = obp4 + slg4
    formatops4 = str(ops4)
    OPS4 = formatops4[0:5]
    #print (OPS4)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[3, 'Ops'] = float(OPS4)
    df.to_csv("sesames.csv", index=False)
def sesames5ops():
    ops5 = obp5 + slg5
    formatops5 = str(ops5)
    OPS5 = formatops5[0:5]
    #print (OPS5)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[4, 'Ops'] = float(OPS5)
    df.to_csv("sesames.csv", index=False)
def sesames6ops():
    ops6 = obp6 + slg6
    formatops6 = str(ops6)
    OPS6 = formatops6[0:5]
    #print (OPS6)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[5, 'Ops'] = float(OPS6)
    df.to_csv("sesames.csv", index=False)
def sesames7ops():
    ops7 = obp7 + slg7
    formatops7 = str(ops7)
    OPS7 = formatops7[0:5]
    #print (OPS7)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[6, 'Ops'] = float(OPS7)
    df.to_csv("sesames.csv", index=False)
def sesames8ops():
    ops8 = obp8 + slg8
    formatops8 = str(ops8)
    OPS8 = formatops8[0:5]
    #print (OPS8)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[7, 'Ops'] = float(OPS8)
    df.to_csv("sesames.csv", index=False)
def sesames9ops():
    ops9 = obp9 + slg9
    formatops9 = str(ops9)
    OPS9 = formatops9[0:5]
    #print (OPS9)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[8, 'Ops'] = float(OPS9)
    df.to_csv("sesames.csv", index=False)
def pheasant1baa():
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
    #print (hits1)
    #print (atbats1)
    baa1 = int(float(hits1)) / int(float(atbats1))
    formatbaa1 = str(baa1)
    avg1 = formatbaa1[2:5]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[0, 'Ba'] = avg1
    df.to_csv("pheasant.csv", index=False)
def pheasant2baa():
    import csv
    with open('pheasant.csv') as test2:
        csv_reader = csv.reader(test2)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
    #print (hits2)
    #print (atbats2)
    baa2 = int(float(hits2)) / int(float(atbats2))
    formatbaa2 = str(baa2)
    avg2 = formatbaa2[2:5]
    #print (avg2)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[1, 'Ba'] = avg2
    df.to_csv("pheasant.csv", index=False)
def pheasant3baa():
    import csv
    with open('pheasant.csv') as test3:
        csv_reader = csv.reader(test3)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
    #print (hits3)
    #print (atbats3)
    baa3 = int(float(hits3)) / int(float(atbats3))
    formatbaa3 = str(baa3)
    avg3 = formatbaa3[2:5]
    #print (avg3)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[2, 'Ba'] = avg3
    df.to_csv("pheasant.csv", index=False)
def pheasant4baa():
    import csv
    with open('pheasant.csv') as test4:
        csv_reader = csv.reader(test4)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
    #print (hits4)
    #print (atbats4)
    baa4 = int(float(hits4)) / int(float(atbats4))
    formatbaa4 = str(baa4)
    avg4 = formatbaa4[2:5]
    #print (avg4)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[3, 'Ba'] = avg4
    df.to_csv("pheasant.csv", index=False)
def pheasant5baa():
    import csv
    with open('pheasant.csv') as test5:
        csv_reader = csv.reader(test5)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
    #print (hits5)
    #print (atbats5)
    baa5 = int(float(hits5)) / int(float(atbats5))
    formatbaa5 = str(baa5)
    avg5 = formatbaa5[2:5]
    #print (avg5)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[4, 'Ba'] = avg5
    df.to_csv("pheasant.csv", index=False)
def pheasant6baa():
    import csv
    with open('pheasant.csv') as test6:
        csv_reader = csv.reader(test6)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
    #print (hits6)
    #print (atbats6)
    baa6 = int(float(hits6)) / int(float(atbats6))
    formatbaa6 = str(baa6)
    avg6 = formatbaa6[2:5]
    #print (avg6)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[5, 'Ba'] = avg6
    df.to_csv("pheasant.csv", index=False)
def pheasant7baa():
    import csv
    with open('pheasant.csv') as test7:
        csv_reader = csv.reader(test7)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
    #print (hits7)
    #print (atbats7)
    baa7 = int(float(hits7)) / int(float(atbats7))
    formatbaa7 = str(baa7)
    avg7 = formatbaa7[2:5]
    #print (avg7)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[6, 'Ba'] = avg7
    df.to_csv("pheasant.csv", index=False)
def pheasant8baa():
    import csv
    with open('pheasant.csv') as test8:
        csv_reader = csv.reader(test8)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
    #print (hits8)
    #print (atbats8)
    baa8 = int(float(hits8)) / int(float(atbats8))
    formatbaa8 = str(baa8)
    avg8 = formatbaa8[2:5]
    #print (avg8)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[7, 'Ba'] = avg8
    df.to_csv("pheasant.csv", index=False)
def pheasant9baa():
    import csv
    with open('pheasant.csv') as test9:
        csv_reader = csv.reader(test9)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
    #print (hits9)
    #print (atbats9)
    baa9 = int(float(hits9)) / int(float(atbats9))
    formatbaa9 = str(baa9)
    avg9 = formatbaa9[2:5]
    #print (avg9)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[8, 'Ba'] = avg9
    df.to_csv("pheasant.csv", index=False)
def pheasant1obp():
    global obp1
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                hits1 =(row[1])
            if index == 1:
                atbats1 =(row[2])
            if index == 1:
                walks1 =(row[4])
    #print (hits1)
    #print (atbats1)
    #print (walks1)
    obp1 = (int(float(hits1)) + int(float(walks1))) / (int(float(atbats1)) + int(float(walks1)))
    formatobp1 = str(obp1)
    OBP1 = formatobp1[2:5]
    #print (OBP1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[0, 'Obp'] = OBP1
    df.to_csv("pheasant.csv", index=False)
def pheasant2obp():
    global obp2
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                hits2 =(row[1])
            if index == 2:
                atbats2 =(row[2])
            if index == 2:
                walks2 =(row[4])
    #print (hits2)
    #print (atbats2)
    #print (walks2)
    obp2 = (int(float(hits2)) + int(float(walks2))) / (int(float(atbats2)) + int(float(walks2)))
    formatobp2 = str(obp2)
    OBP2 = formatobp2[2:5]
    #print (OBP2)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[1, 'Obp'] = OBP2
    df.to_csv("pheasant.csv", index=False)
def pheasant3obp():
    global obp3
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                hits3 =(row[1])
            if index == 3:
                atbats3 =(row[2])
            if index == 3:
                walks3 =(row[4])
    #print (hits3)
    #print (atbats3)
    #print (walks3)
    obp3 = (int(float(hits3)) + int(float(walks3))) / (int(float(atbats3)) + int(float(walks3)))
    formatobp3 = str(obp3)
    OBP3 = formatobp3[2:5]
    #print (OBP3)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[2, 'Obp'] = OBP3
    df.to_csv("pheasant.csv", index=False)
def pheasant4obp():
    global obp4
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                hits4 =(row[1])
            if index == 4:
                atbats4 =(row[2])
            if index == 4:
                walks4 =(row[4])
    #print (hits4)
    #print (atbats4)
    #print (walks4)
    obp4 = (int(float(hits4)) + int(float(walks4))) / (int(float(atbats4)) + int(float(walks4)))
    formatobp4 = str(obp4)
    OBP4 = formatobp4[2:5]
    #print (OBP4)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[3, 'Obp'] = OBP4
    df.to_csv("pheasant.csv", index=False)
def pheasant5obp():
    global obp5
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                hits5 =(row[1])
            if index == 5:
                atbats5 =(row[2])
            if index == 5:
                walks5 =(row[4])
    #print (hits5)
    #print (atbats5)
    #print (walks5)
    obp5 = (int(float(hits5)) + int(float(walks5))) / (int(float(atbats5)) + int(float(walks5)))
    formatobp5 = str(obp5)
    OBP5 = formatobp5[2:5]
    #print (OBP5)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[4, 'Obp'] = OBP5
    df.to_csv("pheasant.csv", index=False)
def pheasant6obp():
    global obp6
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                hits6 =(row[1])
            if index == 6:
                atbats6 =(row[2])
            if index == 6:
                walks6 =(row[4])
    #print (hits6)
    #print (atbats6)
    #print (walks6)
    obp6 = (int(float(hits6)) + int(float(walks6))) / (int(float(atbats6)) + int(float(walks6)))
    formatobp6 = str(obp6)
    OBP6 = formatobp6[2:5]
    #print (OBP6)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[5, 'Obp'] = OBP6
    df.to_csv("pheasant.csv", index=False)
def pheasant7obp():
    global obp7
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                hits7 =(row[1])
            if index == 7:
                atbats7 =(row[2])
            if index == 7:
                walks7 =(row[4])
    #print (hits7)
    #print (atbats7)
    #print (walks7)
    obp7 = (int(float(hits7)) + int(float(walks7))) / (int(float(atbats7)) + int(float(walks7)))
    formatobp7 = str(obp7)
    OBP7 = formatobp7[2:5]
    #print (OBP7)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[6, 'Obp'] = OBP7
    df.to_csv("pheasant.csv", index=False)
def pheasant8obp():
    global obp8
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                hits8 =(row[1])
            if index == 8:
                atbats8 =(row[2])
            if index == 8:
                walks8 =(row[4])
    #print (hits8)
    #print (atbats8)
    #print (walks8)
    obp8 = (int(float(hits8)) + int(float(walks8))) / (int(float(atbats8)) + int(float(walks8)))
    formatobp8 = str(obp8)
    OBP8 = formatobp8[2:5]
    #print (OBP8)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[7, 'Obp'] = OBP8
    df.to_csv("pheasant.csv", index=False)
def pheasant9obp():
    global obp9
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                hits9 =(row[1])
            if index == 9:
                atbats9 =(row[2])
            if index == 9:
                walks9 =(row[4])
    #print (hits9)
    #print (atbats9)
    #print (walks9)
    obp9 = (int(float(hits9)) + int(float(walks9))) / (int(float(atbats9)) + int(float(walks9)))
    formatobp9 = str(obp9)
    OBP9 = formatobp9[2:5]
    #print (OBP9)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[8, 'Obp'] = OBP9
    df.to_csv("pheasant.csv", index=False)
def pheasant1slg():
    global slg1
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                singles1 =(row[5])
            if index == 1:
                doubles1 =(row[6])
            if index == 1:
                triples1 =(row[7])
            if index == 1:
                hrs1 =(row[3])
            if index == 1:
                atbats1 =(row[2])
    #print (singles1)
    #print (doubles1)
    #print (triples1)
    #print (hrs1)
    #print (atbats1)
    slg1 = ((int(float(singles1))) + (int(float(doubles1))*2) + (int(float(triples1))*3) + (int(float(hrs1))*4)) / int(float(atbats1))
    formatobp1 = str(slg1)
    SLG1 = formatobp1[2:5]
    #print (SLG1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[0, 'Slg'] = SLG1
    df.to_csv("pheasant.csv", index=False)
def pheasant2slg():
    global slg2
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                singles2 =(row[5])
            if index == 2:
                doubles2 =(row[6])
            if index == 2:
                triples2 =(row[7])
            if index == 2:
                hrs2 =(row[3])
            if index == 2:
                atbats2 =(row[2])
    #print (singles2)
    #print (doubles2)
    #print (triples2)
    #print (hrs2)
    #print (atbats2)
    slg2 = ((int(float(singles2))) + (int(float(doubles2))*2) + (int(float(triples2))*3) + (int(float(hrs2))*4)) / int(float(atbats2))
    formatobp2 = str(slg2)
    SLG2 = formatobp2[2:5]
    #print (SLG2)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[1, 'Slg'] = SLG2
    df.to_csv("pheasant.csv", index=False)
def pheasant3slg():
    global slg3
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                singles3 =(row[5])
            if index == 3:
                doubles3 =(row[6])
            if index == 3:
                triples3 =(row[7])
            if index == 3:
                hrs3 =(row[3])
            if index == 3:
                atbats3 =(row[2])
    #print (singles3)
    #print (doubles3)
    #print (triples3)
    #print (hrs3)
    #print (atbats3)
    slg3 = ((int(float(singles3))) + (int(float(doubles3))*2) + (int(float(triples3))*3) + (int(float(hrs3))*4)) / int(float(atbats3))
    formatobp3 = str(slg3)
    SLG3 = formatobp3[2:5]
    #print (SLG3)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[2, 'Slg'] = SLG3
    df.to_csv("pheasant.csv", index=False)
def pheasant4slg():
    global slg4
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                singles4 =(row[5])
            if index == 4:
                doubles4 =(row[6])
            if index == 4:
                triples4 =(row[7])
            if index == 4:
                hrs4 =(row[3])
            if index == 4:
                atbats4 =(row[2])
    #print (singles4)
    #print (doubles4)
    #print (triples4)
    #print (hrs4)
    #print (atbats4)
    slg4 = ((int(float(singles4))) + (int(float(doubles4))*2) + (int(float(triples4))*3) + (int(float(hrs4))*4)) / int(float(atbats4))
    formatobp4 = str(slg4)
    SLG4 = formatobp4[2:5]
    #print (SLG4)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[3, 'Slg'] = SLG4
    df.to_csv("pheasant.csv", index=False)
def pheasant5slg():
    global slg5
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                singles5 =(row[5])
            if index == 5:
                doubles5 =(row[6])
            if index == 5:
                triples5 =(row[7])
            if index == 5:
                hrs5 =(row[3])
            if index == 5:
                atbats5 =(row[2])
    #print (singles5)
    #print (doubles5)
    #print (triples5)
    #print (hrs5)
    #print (atbats5)
    slg5 = ((int(float(singles5))) + (int(float(doubles5))*2) + (int(float(triples5))*3) + (int(float(hrs5))*4)) / int(float(atbats5))
    formatobp5 = str(slg5)
    SLG5 = formatobp5[2:5]
    #print (SLG5)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[4, 'Slg'] = SLG5
    df.to_csv("pheasant.csv", index=False)
def pheasant6slg():
    global slg6
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                singles6 =(row[5])
            if index == 6:
                doubles6 =(row[6])
            if index == 6:
                triples6 =(row[7])
            if index == 6:
                hrs6 =(row[3])
            if index == 6:
                atbats6 =(row[2])
    #print (singles6)
    #print (doubles6)
    #print (triples6)
    #print (hrs6)
    #print (atbats6)
    slg6 = ((int(float(singles6))) + (int(float(doubles6))*2) + (int(float(triples6))*3) + (int(float(hrs6))*4)) / int(float(atbats6))
    formatobp6 = str(slg6)
    SLG6 = formatobp6[2:5]
    #print (SLG6)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[5, 'Slg'] = SLG6
    df.to_csv("pheasant.csv", index=False)
def pheasant7slg():
    global slg7
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                singles7 =(row[5])
            if index == 7:
                doubles7 =(row[6])
            if index == 7:
                triples7 =(row[7])
            if index == 7:
                hrs7 =(row[3])
            if index == 7:
                atbats7 =(row[2])
    #print (singles7)
    #print (doubles7)
    #print (triples7)
    #print (hrs7)
    #print (atbats7)
    slg7 = ((int(float(singles7))) + (int(float(doubles7))*2) + (int(float(triples7))*3) + (int(float(hrs7))*4)) / int(float(atbats7))
    formatobp7 = str(slg7)
    SLG7 = formatobp7[2:5]
    #print (SLG7)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[6, 'Slg'] = SLG7
    df.to_csv("pheasant.csv", index=False)
def pheasant8slg():
    global slg8
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                singles8 =(row[5])
            if index == 8:
                doubles8 =(row[6])
            if index == 8:
                triples8 =(row[7])
            if index == 8:
                hrs8 =(row[3])
            if index == 8:
                atbats8 =(row[2])
    #print (singles8)
    #print (doubles8)
    #print (triples8)
    #print (hrs8)
    #print (atbats8)
    slg8 = ((int(float(singles8))) + (int(float(doubles8))*2) + (int(float(triples8))*3) + (int(float(hrs8))*4)) / int(float(atbats8))
    formatobp8 = str(slg8)
    SLG8 = formatobp8[2:5]
    #print (SLG8)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[7, 'Slg'] = SLG8
    df.to_csv("pheasant.csv", index=False)
def pheasant9slg():
    global slg9
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                singles9 =(row[5])
            if index == 9:
                doubles9 =(row[6])
            if index == 9:
                triples9 =(row[7])
            if index == 9:
                hrs9 =(row[3])
            if index == 9:
                atbats9 =(row[2])
    #print (singles9)
    #print (doubles9)
    #print (triples9)
    #print (hrs9)
    #print (atbats9)
    slg9 = ((int(float(singles9))) + (int(float(doubles9))*2) + (int(float(triples9))*3) + (int(float(hrs9))*4)) / int(float(atbats9))
    formatobp9 = str(slg9)
    SLG9 = formatobp9[2:5]
    #print (SLG9)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[8, 'Slg'] = SLG9
    df.to_csv("pheasant.csv", index=False)
def pheasant1ops():
    ops1 = obp1 + slg1
    formatops1 = str(ops1)
    OPS1 = formatops1[0:5]
    #print (OPS1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[0, 'Ops'] = float(OPS1)
    df.to_csv("pheasant.csv", index=False)
def pheasant2ops():
    ops2 = obp2 + slg2
    formatops2 = str(ops2)
    OPS2 = formatops2[0:5]
    #print (OPS2)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[1, 'Ops'] = float(OPS2)
    df.to_csv("pheasant.csv", index=False)
def pheasant3ops():
    ops3 = obp3 + slg3
    formatops3 = str(ops3)
    OPS3 = formatops3[0:5]
    #print (OPS3)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[2, 'Ops'] = float(OPS3)
    df.to_csv("pheasant.csv", index=False)
def pheasant4ops():
    ops4 = obp4 + slg4
    formatops4 = str(ops4)
    OPS4 = formatops4[0:5]
    #print (OPS4)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[3, 'Ops'] = float(OPS4)
    df.to_csv("pheasant.csv", index=False)
def pheasant5ops():
    ops5 = obp5 + slg5
    formatops5 = str(ops5)
    OPS5 = formatops5[0:5]
    #print (OPS5)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[4, 'Ops'] = float(OPS5)
    df.to_csv("pheasant.csv", index=False)
def pheasant6ops():
    ops6 = obp6 + slg6
    formatops6 = str(ops6)
    OPS6 = formatops6[0:5]
    #print (OPS6)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[5, 'Ops'] = float(OPS6)
    df.to_csv("pheasant.csv", index=False)
def pheasant7ops():
    ops7 = obp7 + slg7
    formatops7 = str(ops7)
    OPS7 = formatops7[0:5]
    #print (OPS7)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[6, 'Ops'] = float(OPS7)
    df.to_csv("pheasant.csv", index=False)
def pheasant8ops():
    ops8 = obp8 + slg8
    formatops8 = str(ops8)
    OPS8 = formatops8[0:5]
    #print (OPS8)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[7, 'Ops'] = float(OPS8)
    df.to_csv("pheasant.csv", index=False)
def pheasant9ops():
    ops9 = obp9 + slg9
    formatops9 = str(ops9)
    OPS9 = formatops9[0:5]
    #print (OPS9)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[8, 'Ops'] = float(OPS9)
    df.to_csv("pheasant.csv", index=False)