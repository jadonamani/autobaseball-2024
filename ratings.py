import random
def blondes():
    import csv
    with open('blondesspecs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                age1 =(row[5])
            if index == 2:
                age2 =(row[5])
            if index == 3:
                age3 =(row[5])
            if index == 4:
                age4 =(row[5])
            if index == 5:
                age5 =(row[5])
            if index == 6:
                age6 =(row[5])
            if index == 7:
                age7 =(row[5])
            if index == 8:
                age8 =(row[5])
            if index == 9:
                age9 =(row[5])
            if index == 18:
                age10 =(row[5])
            if index == 19:
                age11 =(row[5])
            if index == 20:
                age12 =(row[5])
            if index == 21:
                age13 =(row[5])
            if index == 22:
                age14 =(row[5])
            if index == 23:
                age15 =(row[5])
            if index == 24:
                age16 =(row[5])
            if index == 25:
                age17 =(row[5])
            if index == 26:
                age18 =(row[5])
            if index == 27:
                age19 =(row[5])
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age1 = round(float(age1))
    if (int(age1) == 25 or int(age1) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[0, 'Acc'] += accdie
        df.loc[0, 'Pow'] += powdie
        df.loc[0, 'Speed'] += speeddie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age1) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[0, 'Acc'] += daccdie
        df.loc[0, 'Pow'] += dpowdie
        df.loc[0, 'Speed'] += dspeeddie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age2 = round(float(age2))
    if (int(age2) == 25 or int(age2) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[1, 'Acc'] += accdie
        df.loc[1, 'Pow'] += powdie
        df.loc[1, 'Speed'] += speeddie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age2) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[1, 'Acc'] += daccdie
        df.loc[1, 'Pow'] += dpowdie
        df.loc[1, 'Speed'] += dspeeddie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age3 = round(float(age3))
    if (int(age3) == 25 or int(age3) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[2, 'Acc'] += accdie
        df.loc[2, 'Pow'] += powdie
        df.loc[2, 'Speed'] += speeddie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age3) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[2, 'Acc'] += daccdie
        df.loc[2, 'Pow'] += dpowdie
        df.loc[2, 'Speed'] += dspeeddie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age4 = round(float(age4))
    if (int(age4) == 25 or int(age4) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[3, 'Acc'] += accdie
        df.loc[3, 'Pow'] += powdie
        df.loc[3, 'Speed'] += speeddie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age4) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[3, 'Acc'] += daccdie
        df.loc[3, 'Pow'] += dpowdie
        df.loc[3, 'Speed'] += dspeeddie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age5 = round(float(age5))
    if (int(age5) == 25 or int(age5) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[4, 'Acc'] += accdie
        df.loc[4, 'Pow'] += powdie
        df.loc[4, 'Speed'] += speeddie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age5) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[4, 'Acc'] += daccdie
        df.loc[4, 'Pow'] += dpowdie
        df.loc[4, 'Speed'] += dspeeddie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age6 = round(float(age6))
    if (int(age6) == 25 or int(age6) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[5, 'Acc'] += accdie
        df.loc[5, 'Pow'] += powdie
        df.loc[5, 'Speed'] += speeddie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age6) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[5, 'Acc'] += daccdie
        df.loc[5, 'Pow'] += dpowdie
        df.loc[5, 'Speed'] += dspeeddie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age7 = round(float(age7))
    if (int(age7) == 25 or int(age7) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[6, 'Acc'] += accdie
        df.loc[6, 'Pow'] += powdie
        df.loc[6, 'Speed'] += speeddie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age7) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[6, 'Acc'] += daccdie
        df.loc[6, 'Pow'] += dpowdie
        df.loc[6, 'Speed'] += dspeeddie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age8 = round(float(age8))
    if (int(age8) == 25 or int(age8) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[7, 'Acc'] += accdie
        df.loc[7, 'Pow'] += powdie
        df.loc[7, 'Speed'] += speeddie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age8) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[7, 'Acc'] += daccdie
        df.loc[7, 'Pow'] += dpowdie
        df.loc[7, 'Speed'] += dspeeddie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age9 = round(float(age9))
    if (int(age9) == 25 or int(age9) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[8, 'Acc'] += accdie
        df.loc[8, 'Pow'] += powdie
        df.loc[8, 'Speed'] += speeddie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age9) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[8, 'Acc'] += daccdie
        df.loc[8, 'Pow'] += dpowdie
        df.loc[8, 'Speed'] += dspeeddie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age10 = round(float(age10))
    if (int(age10) == 25 or int(age10) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[17, 'Acc'] += accdie
        df.loc[17, 'Pow'] += powdie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age10) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[17, 'Acc'] += daccdie
        df.loc[17, 'Pow'] += dpowdie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age11 = round(float(age11))
    if (int(age11) == 25 or int(age11) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[18, 'Acc'] += accdie
        df.loc[18, 'Pow'] += powdie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age11) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[18, 'Acc'] += daccdie
        df.loc[18, 'Pow'] += dpowdie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age12 = round(float(age12))
    if (int(age12) == 25 or int(age12) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[19, 'Acc'] += accdie
        df.loc[19, 'Pow'] += powdie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age12) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[19, 'Acc'] += daccdie
        df.loc[19, 'Pow'] += dpowdie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age13 = round(float(age13))
    if (int(age13) == 25 or int(age13) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[20, 'Acc'] += accdie
        df.loc[20, 'Pow'] += powdie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age13) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[20, 'Acc'] += daccdie
        df.loc[20, 'Pow'] += dpowdie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age14 = round(float(age14))
    if (int(age14) == 25 or int(age14) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[21, 'Acc'] += accdie
        df.loc[21, 'Pow'] += powdie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age14) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[21, 'Acc'] += daccdie
        df.loc[21, 'Pow'] += dpowdie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age15 = round(float(age15))
    if (int(age15) == 25 or int(age15) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[22, 'Acc'] += accdie
        df.loc[22, 'Pow'] += powdie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age15) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[22, 'Acc'] += daccdie
        df.loc[22, 'Pow'] += dpowdie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age16 = round(float(age16))
    if (int(age16) == 25 or int(age16) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[23, 'Acc'] += accdie
        df.loc[23, 'Pow'] += powdie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age16) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[23, 'Acc'] += daccdie
        df.loc[23, 'Pow'] += dpowdie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age17 = round(float(age17))
    if (int(age17) == 25 or int(age17) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[24, 'Acc'] += accdie
        df.loc[24, 'Pow'] += powdie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age17) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[24, 'Acc'] += daccdie
        df.loc[24, 'Pow'] += dpowdie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age18 = round(float(age18))
    if (int(age18) == 25 or int(age18) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[25, 'Acc'] += accdie
        df.loc[25, 'Pow'] += powdie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age18) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[25, 'Acc'] += daccdie
        df.loc[25, 'Pow'] += dpowdie
        df.to_csv("blondesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age19 = round(float(age19))
    if (int(age19) == 25 or int(age19) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[26, 'Acc'] += accdie
        df.loc[26, 'Pow'] += powdie
        df.to_csv("blondesspecs.csv", index=False)
    if (int(age19) >=35):
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[26, 'Acc'] += daccdie
        df.loc[26, 'Pow'] += dpowdie
        df.to_csv("blondesspecs.csv", index=False)
def arches():
    import csv
    with open('archesspecs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                age1 =(row[5])
            if index == 2:
                age2 =(row[5])
            if index == 3:
                age3 =(row[5])
            if index == 4:
                age4 =(row[5])
            if index == 5:
                age5 =(row[5])
            if index == 6:
                age6 =(row[5])
            if index == 7:
                age7 =(row[5])
            if index == 8:
                age8 =(row[5])
            if index == 9:
                age9 =(row[5])
            if index == 18:
                age10 =(row[5])
            if index == 19:
                age11 =(row[5])
            if index == 20:
                age12 =(row[5])
            if index == 21:
                age13 =(row[5])
            if index == 22:
                age14 =(row[5])
            if index == 23:
                age15 =(row[5])
            if index == 24:
                age16 =(row[5])
            if index == 25:
                age17 =(row[5])
            if index == 26:
                age18 =(row[5])
            if index == 27:
                age19 =(row[5])
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age1 = round(float(age1))
    if (int(age1) == 25 or int(age1) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[0, 'Acc'] += accdie
        df.loc[0, 'Pow'] += powdie
        df.loc[0, 'Speed'] += speeddie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age1) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[0, 'Acc'] += daccdie
        df.loc[0, 'Pow'] += dpowdie
        df.loc[0, 'Speed'] += dspeeddie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age2 = round(float(age2))
    if (int(age2) == 25 or int(age2) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[1, 'Acc'] += accdie
        df.loc[1, 'Pow'] += powdie
        df.loc[1, 'Speed'] += speeddie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age2) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[1, 'Acc'] += daccdie
        df.loc[1, 'Pow'] += dpowdie
        df.loc[1, 'Speed'] += dspeeddie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age3 = round(float(age3))
    if (int(age3) == 25 or int(age3) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[2, 'Acc'] += accdie
        df.loc[2, 'Pow'] += powdie
        df.loc[2, 'Speed'] += speeddie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age3) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[2, 'Acc'] += daccdie
        df.loc[2, 'Pow'] += dpowdie
        df.loc[2, 'Speed'] += dspeeddie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age4 = round(float(age4))
    if (int(age4) == 25 or int(age4) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[3, 'Acc'] += accdie
        df.loc[3, 'Pow'] += powdie
        df.loc[3, 'Speed'] += speeddie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age4) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[3, 'Acc'] += daccdie
        df.loc[3, 'Pow'] += dpowdie
        df.loc[3, 'Speed'] += dspeeddie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age5 = round(float(age5))
    if (int(age5) == 25 or int(age5) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[4, 'Acc'] += accdie
        df.loc[4, 'Pow'] += powdie
        df.loc[4, 'Speed'] += speeddie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age5) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[4, 'Acc'] += daccdie
        df.loc[4, 'Pow'] += dpowdie
        df.loc[4, 'Speed'] += dspeeddie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age6 = round(float(age6))
    if (int(age6) == 25 or int(age6) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[5, 'Acc'] += accdie
        df.loc[5, 'Pow'] += powdie
        df.loc[5, 'Speed'] += speeddie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age6) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[5, 'Acc'] += daccdie
        df.loc[5, 'Pow'] += dpowdie
        df.loc[5, 'Speed'] += dspeeddie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age7 = round(float(age7))
    if (int(age7) == 25 or int(age7) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[6, 'Acc'] += accdie
        df.loc[6, 'Pow'] += powdie
        df.loc[6, 'Speed'] += speeddie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age7) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[6, 'Acc'] += daccdie
        df.loc[6, 'Pow'] += dpowdie
        df.loc[6, 'Speed'] += dspeeddie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age8 = round(float(age8))
    if (int(age8) == 25 or int(age8) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[7, 'Acc'] += accdie
        df.loc[7, 'Pow'] += powdie
        df.loc[7, 'Speed'] += speeddie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age8) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[7, 'Acc'] += daccdie
        df.loc[7, 'Pow'] += dpowdie
        df.loc[7, 'Speed'] += dspeeddie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age9 = round(float(age9))
    if (int(age9) == 25 or int(age9) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[8, 'Acc'] += accdie
        df.loc[8, 'Pow'] += powdie
        df.loc[8, 'Speed'] += speeddie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age9) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[8, 'Acc'] += daccdie
        df.loc[8, 'Pow'] += dpowdie
        df.loc[8, 'Speed'] += dspeeddie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age10 = round(float(age10))
    if (int(age10) == 25 or int(age10) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[17, 'Acc'] += accdie
        df.loc[17, 'Pow'] += powdie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age10) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[17, 'Acc'] += daccdie
        df.loc[17, 'Pow'] += dpowdie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age11 = round(float(age11))
    if (int(age11) == 25 or int(age11) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[18, 'Acc'] += accdie
        df.loc[18, 'Pow'] += powdie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age11) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[18, 'Acc'] += daccdie
        df.loc[18, 'Pow'] += dpowdie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age12 = round(float(age12))
    if (int(age12) == 25 or int(age12) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[19, 'Acc'] += accdie
        df.loc[19, 'Pow'] += powdie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age12) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[19, 'Acc'] += daccdie
        df.loc[19, 'Pow'] += dpowdie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age13 = round(float(age13))
    if (int(age13) == 25 or int(age13) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[20, 'Acc'] += accdie
        df.loc[20, 'Pow'] += powdie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age13) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[20, 'Acc'] += daccdie
        df.loc[20, 'Pow'] += dpowdie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age14 = round(float(age14))
    if (int(age14) == 25 or int(age14) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[21, 'Acc'] += accdie
        df.loc[21, 'Pow'] += powdie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age14) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[21, 'Acc'] += daccdie
        df.loc[21, 'Pow'] += dpowdie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age15 = round(float(age15))
    if (int(age15) == 25 or int(age15) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[22, 'Acc'] += accdie
        df.loc[22, 'Pow'] += powdie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age15) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[22, 'Acc'] += daccdie
        df.loc[22, 'Pow'] += dpowdie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age16 = round(float(age16))
    if (int(age16) == 25 or int(age16) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[23, 'Acc'] += accdie
        df.loc[23, 'Pow'] += powdie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age16) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[23, 'Acc'] += daccdie
        df.loc[23, 'Pow'] += dpowdie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age17 = round(float(age17))
    if (int(age17) == 25 or int(age17) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[24, 'Acc'] += accdie
        df.loc[24, 'Pow'] += powdie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age17) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[24, 'Acc'] += daccdie
        df.loc[24, 'Pow'] += dpowdie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age18 = round(float(age18))
    if (int(age18) == 25 or int(age18) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[25, 'Acc'] += accdie
        df.loc[25, 'Pow'] += powdie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age18) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[25, 'Acc'] += daccdie
        df.loc[25, 'Pow'] += dpowdie
        df.to_csv("archesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age19 = round(float(age19))
    if (int(age19) == 25 or int(age19) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[26, 'Acc'] += accdie
        df.loc[26, 'Pow'] += powdie
        df.to_csv("archesspecs.csv", index=False)
    if (int(age19) >=35):
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[26, 'Acc'] += daccdie
        df.loc[26, 'Pow'] += dpowdie
        df.to_csv("archesspecs.csv", index=False)
def cheesestakes():
    import csv
    with open('cheesestakesspecs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                age1 =(row[5])
            if index == 2:
                age2 =(row[5])
            if index == 3:
                age3 =(row[5])
            if index == 4:
                age4 =(row[5])
            if index == 5:
                age5 =(row[5])
            if index == 6:
                age6 =(row[5])
            if index == 7:
                age7 =(row[5])
            if index == 8:
                age8 =(row[5])
            if index == 9:
                age9 =(row[5])
            if index == 18:
                age10 =(row[5])
            if index == 19:
                age11 =(row[5])
            if index == 20:
                age12 =(row[5])
            if index == 21:
                age13 =(row[5])
            if index == 22:
                age14 =(row[5])
            if index == 23:
                age15 =(row[5])
            if index == 24:
                age16 =(row[5])
            if index == 25:
                age17 =(row[5])
            if index == 26:
                age18 =(row[5])
            if index == 27:
                age19 =(row[5])
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age1 = round(float(age1))
    if (int(age1) == 25 or int(age1) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[0, 'Acc'] += accdie
        df.loc[0, 'Pow'] += powdie
        df.loc[0, 'Speed'] += speeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age1) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[0, 'Acc'] += daccdie
        df.loc[0, 'Pow'] += dpowdie
        df.loc[0, 'Speed'] += dspeeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age2 = round(float(age2))
    if (int(age2) == 25 or int(age2) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[1, 'Acc'] += accdie
        df.loc[1, 'Pow'] += powdie
        df.loc[1, 'Speed'] += speeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age2) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[1, 'Acc'] += daccdie
        df.loc[1, 'Pow'] += dpowdie
        df.loc[1, 'Speed'] += dspeeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age3 = round(float(age3))
    if (int(age3) == 25 or int(age3) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[2, 'Acc'] += accdie
        df.loc[2, 'Pow'] += powdie
        df.loc[2, 'Speed'] += speeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age3) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[2, 'Acc'] += daccdie
        df.loc[2, 'Pow'] += dpowdie
        df.loc[2, 'Speed'] += dspeeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age4 = round(float(age4))
    if (int(age4) == 25 or int(age4) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[3, 'Acc'] += accdie
        df.loc[3, 'Pow'] += powdie
        df.loc[3, 'Speed'] += speeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age4) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[3, 'Acc'] += daccdie
        df.loc[3, 'Pow'] += dpowdie
        df.loc[3, 'Speed'] += dspeeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age5 = round(float(age5))
    if (int(age5) == 25 or int(age5) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[4, 'Acc'] += accdie
        df.loc[4, 'Pow'] += powdie
        df.loc[4, 'Speed'] += speeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age5) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[4, 'Acc'] += daccdie
        df.loc[4, 'Pow'] += dpowdie
        df.loc[4, 'Speed'] += dspeeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age6 = round(float(age6))
    if (int(age6) == 25 or int(age6) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[5, 'Acc'] += accdie
        df.loc[5, 'Pow'] += powdie
        df.loc[5, 'Speed'] += speeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age6) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[5, 'Acc'] += daccdie
        df.loc[5, 'Pow'] += dpowdie
        df.loc[5, 'Speed'] += dspeeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age7 = round(float(age7))
    if (int(age7) == 25 or int(age7) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[6, 'Acc'] += accdie
        df.loc[6, 'Pow'] += powdie
        df.loc[6, 'Speed'] += speeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age7) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[6, 'Acc'] += daccdie
        df.loc[6, 'Pow'] += dpowdie
        df.loc[6, 'Speed'] += dspeeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age8 = round(float(age8))
    if (int(age8) == 25 or int(age8) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[7, 'Acc'] += accdie
        df.loc[7, 'Pow'] += powdie
        df.loc[7, 'Speed'] += speeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age8) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[7, 'Acc'] += daccdie
        df.loc[7, 'Pow'] += dpowdie
        df.loc[7, 'Speed'] += dspeeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age9 = round(float(age9))
    if (int(age9) == 25 or int(age9) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[8, 'Acc'] += accdie
        df.loc[8, 'Pow'] += powdie
        df.loc[8, 'Speed'] += speeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age9) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[8, 'Acc'] += daccdie
        df.loc[8, 'Pow'] += dpowdie
        df.loc[8, 'Speed'] += dspeeddie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age10 = round(float(age10))
    if (int(age10) == 25 or int(age10) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[17, 'Acc'] += accdie
        df.loc[17, 'Pow'] += powdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age10) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[17, 'Acc'] += daccdie
        df.loc[17, 'Pow'] += dpowdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age11 = round(float(age11))
    if (int(age11) == 25 or int(age11) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[18, 'Acc'] += accdie
        df.loc[18, 'Pow'] += powdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age11) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[18, 'Acc'] += daccdie
        df.loc[18, 'Pow'] += dpowdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age12 = round(float(age12))
    if (int(age12) == 25 or int(age12) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[19, 'Acc'] += accdie
        df.loc[19, 'Pow'] += powdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age12) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[19, 'Acc'] += daccdie
        df.loc[19, 'Pow'] += dpowdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age13 = round(float(age13))
    if (int(age13) == 25 or int(age13) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[20, 'Acc'] += accdie
        df.loc[20, 'Pow'] += powdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age13) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[20, 'Acc'] += daccdie
        df.loc[20, 'Pow'] += dpowdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age14 = round(float(age14))
    if (int(age14) == 25 or int(age14) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[21, 'Acc'] += accdie
        df.loc[21, 'Pow'] += powdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age14) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[21, 'Acc'] += daccdie
        df.loc[21, 'Pow'] += dpowdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age15 = round(float(age15))
    if (int(age15) == 25 or int(age15) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[22, 'Acc'] += accdie
        df.loc[22, 'Pow'] += powdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age15) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[22, 'Acc'] += daccdie
        df.loc[22, 'Pow'] += dpowdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age16 = round(float(age16))
    if (int(age16) == 25 or int(age16) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[23, 'Acc'] += accdie
        df.loc[23, 'Pow'] += powdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age16) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[23, 'Acc'] += daccdie
        df.loc[23, 'Pow'] += dpowdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age17 = round(float(age17))
    if (int(age17) == 25 or int(age17) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[24, 'Acc'] += accdie
        df.loc[24, 'Pow'] += powdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age17) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[24, 'Acc'] += daccdie
        df.loc[24, 'Pow'] += dpowdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age18 = round(float(age18))
    if (int(age18) == 25 or int(age18) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[25, 'Acc'] += accdie
        df.loc[25, 'Pow'] += powdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age18) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[25, 'Acc'] += daccdie
        df.loc[25, 'Pow'] += dpowdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age19 = round(float(age19))
    if (int(age19) == 25 or int(age19) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[26, 'Acc'] += accdie
        df.loc[26, 'Pow'] += powdie
        df.to_csv("cheesestakesspecs.csv", index=False)
    if (int(age19) >=35):
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[26, 'Acc'] += daccdie
        df.loc[26, 'Pow'] += dpowdie
        df.to_csv("cheesestakesspecs.csv", index=False)
def knights():
    import csv
    with open('knightsspecs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                age1 =(row[5])
            if index == 2:
                age2 =(row[5])
            if index == 3:
                age3 =(row[5])
            if index == 4:
                age4 =(row[5])
            if index == 5:
                age5 =(row[5])
            if index == 6:
                age6 =(row[5])
            if index == 7:
                age7 =(row[5])
            if index == 8:
                age8 =(row[5])
            if index == 9:
                age9 =(row[5])
            if index == 18:
                age10 =(row[5])
            if index == 19:
                age11 =(row[5])
            if index == 20:
                age12 =(row[5])
            if index == 21:
                age13 =(row[5])
            if index == 22:
                age14 =(row[5])
            if index == 23:
                age15 =(row[5])
            if index == 24:
                age16 =(row[5])
            if index == 25:
                age17 =(row[5])
            if index == 26:
                age18 =(row[5])
            if index == 27:
                age19 =(row[5])
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age1 = round(float(age1))
    if (int(age1) == 25 or int(age1) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[0, 'Acc'] += accdie
        df.loc[0, 'Pow'] += powdie
        df.loc[0, 'Speed'] += speeddie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age1) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[0, 'Acc'] += daccdie
        df.loc[0, 'Pow'] += dpowdie
        df.loc[0, 'Speed'] += dspeeddie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age2 = round(float(age2))
    if (int(age2) == 25 or int(age2) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[1, 'Acc'] += accdie
        df.loc[1, 'Pow'] += powdie
        df.loc[1, 'Speed'] += speeddie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age2) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[1, 'Acc'] += daccdie
        df.loc[1, 'Pow'] += dpowdie
        df.loc[1, 'Speed'] += dspeeddie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age3 = round(float(age3))
    if (int(age3) == 25 or int(age3) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[2, 'Acc'] += accdie
        df.loc[2, 'Pow'] += powdie
        df.loc[2, 'Speed'] += speeddie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age3) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[2, 'Acc'] += daccdie
        df.loc[2, 'Pow'] += dpowdie
        df.loc[2, 'Speed'] += dspeeddie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age4 = round(float(age4))
    if (int(age4) == 25 or int(age4) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[3, 'Acc'] += accdie
        df.loc[3, 'Pow'] += powdie
        df.loc[3, 'Speed'] += speeddie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age4) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[3, 'Acc'] += daccdie
        df.loc[3, 'Pow'] += dpowdie
        df.loc[3, 'Speed'] += dspeeddie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age5 = round(float(age5))
    if (int(age5) == 25 or int(age5) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[4, 'Acc'] += accdie
        df.loc[4, 'Pow'] += powdie
        df.loc[4, 'Speed'] += speeddie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age5) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[4, 'Acc'] += daccdie
        df.loc[4, 'Pow'] += dpowdie
        df.loc[4, 'Speed'] += dspeeddie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age6 = round(float(age6))
    if (int(age6) == 25 or int(age6) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[5, 'Acc'] += accdie
        df.loc[5, 'Pow'] += powdie
        df.loc[5, 'Speed'] += speeddie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age6) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[5, 'Acc'] += daccdie
        df.loc[5, 'Pow'] += dpowdie
        df.loc[5, 'Speed'] += dspeeddie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age7 = round(float(age7))
    if (int(age7) == 25 or int(age7) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[6, 'Acc'] += accdie
        df.loc[6, 'Pow'] += powdie
        df.loc[6, 'Speed'] += speeddie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age7) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[6, 'Acc'] += daccdie
        df.loc[6, 'Pow'] += dpowdie
        df.loc[6, 'Speed'] += dspeeddie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age8 = round(float(age8))
    if (int(age8) == 25 or int(age8) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[7, 'Acc'] += accdie
        df.loc[7, 'Pow'] += powdie
        df.loc[7, 'Speed'] += speeddie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age8) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[7, 'Acc'] += daccdie
        df.loc[7, 'Pow'] += dpowdie
        df.loc[7, 'Speed'] += dspeeddie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age9 = round(float(age9))
    if (int(age9) == 25 or int(age9) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[8, 'Acc'] += accdie
        df.loc[8, 'Pow'] += powdie
        df.loc[8, 'Speed'] += speeddie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age9) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[8, 'Acc'] += daccdie
        df.loc[8, 'Pow'] += dpowdie
        df.loc[8, 'Speed'] += dspeeddie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age10 = round(float(age10))
    if (int(age10) == 25 or int(age10) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[17, 'Acc'] += accdie
        df.loc[17, 'Pow'] += powdie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age10) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[17, 'Acc'] += daccdie
        df.loc[17, 'Pow'] += dpowdie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age11 = round(float(age11))
    if (int(age11) == 25 or int(age11) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[18, 'Acc'] += accdie
        df.loc[18, 'Pow'] += powdie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age11) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[18, 'Acc'] += daccdie
        df.loc[18, 'Pow'] += dpowdie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age12 = round(float(age12))
    if (int(age12) == 25 or int(age12) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[19, 'Acc'] += accdie
        df.loc[19, 'Pow'] += powdie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age12) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[19, 'Acc'] += daccdie
        df.loc[19, 'Pow'] += dpowdie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age13 = round(float(age13))
    if (int(age13) == 25 or int(age13) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[20, 'Acc'] += accdie
        df.loc[20, 'Pow'] += powdie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age13) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[20, 'Acc'] += daccdie
        df.loc[20, 'Pow'] += dpowdie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age14 = round(float(age14))
    if (int(age14) == 25 or int(age14) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[21, 'Acc'] += accdie
        df.loc[21, 'Pow'] += powdie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age14) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[21, 'Acc'] += daccdie
        df.loc[21, 'Pow'] += dpowdie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age15 = round(float(age15))
    if (int(age15) == 25 or int(age15) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[22, 'Acc'] += accdie
        df.loc[22, 'Pow'] += powdie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age15) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[22, 'Acc'] += daccdie
        df.loc[22, 'Pow'] += dpowdie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age16 = round(float(age16))
    if (int(age16) == 25 or int(age16) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[23, 'Acc'] += accdie
        df.loc[23, 'Pow'] += powdie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age16) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[23, 'Acc'] += daccdie
        df.loc[23, 'Pow'] += dpowdie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age17 = round(float(age17))
    if (int(age17) == 25 or int(age17) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[24, 'Acc'] += accdie
        df.loc[24, 'Pow'] += powdie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age17) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[24, 'Acc'] += daccdie
        df.loc[24, 'Pow'] += dpowdie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age18 = round(float(age18))
    if (int(age18) == 25 or int(age18) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[25, 'Acc'] += accdie
        df.loc[25, 'Pow'] += powdie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age18) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[25, 'Acc'] += daccdie
        df.loc[25, 'Pow'] += dpowdie
        df.to_csv("knightsspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age19 = round(float(age19))
    if (int(age19) == 25 or int(age19) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[26, 'Acc'] += accdie
        df.loc[26, 'Pow'] += powdie
        df.to_csv("knightsspecs.csv", index=False)
    if (int(age19) >=35):
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[26, 'Acc'] += daccdie
        df.loc[26, 'Pow'] += dpowdie
        df.to_csv("knightsspecs.csv", index=False)
def manitees():
    import csv
    with open('maniteesspecs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                age1 =(row[5])
            if index == 2:
                age2 =(row[5])
            if index == 3:
                age3 =(row[5])
            if index == 4:
                age4 =(row[5])
            if index == 5:
                age5 =(row[5])
            if index == 6:
                age6 =(row[5])
            if index == 7:
                age7 =(row[5])
            if index == 8:
                age8 =(row[5])
            if index == 9:
                age9 =(row[5])
            if index == 18:
                age10 =(row[5])
            if index == 19:
                age11 =(row[5])
            if index == 20:
                age12 =(row[5])
            if index == 21:
                age13 =(row[5])
            if index == 22:
                age14 =(row[5])
            if index == 23:
                age15 =(row[5])
            if index == 24:
                age16 =(row[5])
            if index == 25:
                age17 =(row[5])
            if index == 26:
                age18 =(row[5])
            if index == 27:
                age19 =(row[5])
            if index == 28:
                age20 =(row[5])
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age1 = round(float(age1))
    if (int(age1) == 25 or int(age1) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[0, 'Acc'] += accdie
        df.loc[0, 'Pow'] += powdie
        df.loc[0, 'Speed'] += speeddie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age1) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[0, 'Acc'] += daccdie
        df.loc[0, 'Pow'] += dpowdie
        df.loc[0, 'Speed'] += dspeeddie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age2 = round(float(age2))
    if (int(age2) == 25 or int(age2) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[1, 'Acc'] += accdie
        df.loc[1, 'Pow'] += powdie
        df.loc[1, 'Speed'] += speeddie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age2) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[1, 'Acc'] += daccdie
        df.loc[1, 'Pow'] += dpowdie
        df.loc[1, 'Speed'] += dspeeddie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age3 = round(float(age3))
    if (int(age3) == 25 or int(age3) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[2, 'Acc'] += accdie
        df.loc[2, 'Pow'] += powdie
        df.loc[2, 'Speed'] += speeddie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age3) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[2, 'Acc'] += daccdie
        df.loc[2, 'Pow'] += dpowdie
        df.loc[2, 'Speed'] += dspeeddie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age4 = round(float(age4))
    if (int(age4) == 25 or int(age4) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[3, 'Acc'] += accdie
        df.loc[3, 'Pow'] += powdie
        df.loc[3, 'Speed'] += speeddie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age4) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[3, 'Acc'] += daccdie
        df.loc[3, 'Pow'] += dpowdie
        df.loc[3, 'Speed'] += dspeeddie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age5 = round(float(age5))
    if (int(age5) == 25 or int(age5) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[4, 'Acc'] += accdie
        df.loc[4, 'Pow'] += powdie
        df.loc[4, 'Speed'] += speeddie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age5) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[4, 'Acc'] += daccdie
        df.loc[4, 'Pow'] += dpowdie
        df.loc[4, 'Speed'] += dspeeddie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age6 = round(float(age6))
    if (int(age6) == 25 or int(age6) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[5, 'Acc'] += accdie
        df.loc[5, 'Pow'] += powdie
        df.loc[5, 'Speed'] += speeddie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age6) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[5, 'Acc'] += daccdie
        df.loc[5, 'Pow'] += dpowdie
        df.loc[5, 'Speed'] += dspeeddie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age7 = round(float(age7))
    if (int(age7) == 25 or int(age7) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[6, 'Acc'] += accdie
        df.loc[6, 'Pow'] += powdie
        df.loc[6, 'Speed'] += speeddie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age7) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[6, 'Acc'] += daccdie
        df.loc[6, 'Pow'] += dpowdie
        df.loc[6, 'Speed'] += dspeeddie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age8 = round(float(age8))
    if (int(age8) == 25 or int(age8) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[7, 'Acc'] += accdie
        df.loc[7, 'Pow'] += powdie
        df.loc[7, 'Speed'] += speeddie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age8) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[7, 'Acc'] += daccdie
        df.loc[7, 'Pow'] += dpowdie
        df.loc[7, 'Speed'] += dspeeddie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age9 = round(float(age9))
    if (int(age9) == 25 or int(age9) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[8, 'Acc'] += accdie
        df.loc[8, 'Pow'] += powdie
        df.loc[8, 'Speed'] += speeddie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age9) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[8, 'Acc'] += daccdie
        df.loc[8, 'Pow'] += dpowdie
        df.loc[8, 'Speed'] += dspeeddie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age10 = round(float(age10))
    if (int(age10) == 25 or int(age10) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[17, 'Acc'] += accdie
        df.loc[17, 'Pow'] += powdie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age10) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[17, 'Acc'] += daccdie
        df.loc[17, 'Pow'] += dpowdie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age11 = round(float(age11))
    if (int(age11) == 25 or int(age11) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[18, 'Acc'] += accdie
        df.loc[18, 'Pow'] += powdie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age11) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[18, 'Acc'] += daccdie
        df.loc[18, 'Pow'] += dpowdie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age12 = round(float(age12))
    if (int(age12) == 25 or int(age12) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[19, 'Acc'] += accdie
        df.loc[19, 'Pow'] += powdie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age12) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[19, 'Acc'] += daccdie
        df.loc[19, 'Pow'] += dpowdie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age13 = round(float(age13))
    if (int(age13) == 25 or int(age13) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[20, 'Acc'] += accdie
        df.loc[20, 'Pow'] += powdie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age13) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[20, 'Acc'] += daccdie
        df.loc[20, 'Pow'] += dpowdie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age14 = round(float(age14))
    if (int(age14) == 25 or int(age14) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[21, 'Acc'] += accdie
        df.loc[21, 'Pow'] += powdie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age14) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[21, 'Acc'] += daccdie
        df.loc[21, 'Pow'] += dpowdie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age15 = round(float(age15))
    if (int(age15) == 25 or int(age15) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[22, 'Acc'] += accdie
        df.loc[22, 'Pow'] += powdie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age15) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[22, 'Acc'] += daccdie
        df.loc[22, 'Pow'] += dpowdie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age16 = round(float(age16))
    if (int(age16) == 25 or int(age16) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[23, 'Acc'] += accdie
        df.loc[23, 'Pow'] += powdie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age16) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[23, 'Acc'] += daccdie
        df.loc[23, 'Pow'] += dpowdie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age17 = round(float(age17))
    if (int(age17) == 25 or int(age17) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[24, 'Acc'] += accdie
        df.loc[24, 'Pow'] += powdie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age17) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[24, 'Acc'] += daccdie
        df.loc[24, 'Pow'] += dpowdie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age18 = round(float(age18))
    if (int(age18) == 25 or int(age18) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[25, 'Acc'] += accdie
        df.loc[25, 'Pow'] += powdie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age18) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[25, 'Acc'] += daccdie
        df.loc[25, 'Pow'] += dpowdie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age19 = round(float(age19))
    if (int(age19) == 25 or int(age19) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[26, 'Acc'] += accdie
        df.loc[26, 'Pow'] += powdie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age19) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[26, 'Acc'] += daccdie
        df.loc[26, 'Pow'] += dpowdie
        df.to_csv("maniteesspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age20 = round(float(age20))
    if (int(age20) == 25 or int(age20) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[27, 'Acc'] += accdie
        df.loc[27, 'Pow'] += powdie
        df.to_csv("maniteesspecs.csv", index=False)
    if (int(age20) >=35):
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[27, 'Acc'] += daccdie
        df.loc[27, 'Pow'] += dpowdie
        df.to_csv("maniteesspecs.csv", index=False)
def monkeys():
    import csv
    with open('monkeysspecs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                age1 =(row[5])
            if index == 2:
                age2 =(row[5])
            if index == 3:
                age3 =(row[5])
            if index == 4:
                age4 =(row[5])
            if index == 5:
                age5 =(row[5])
            if index == 6:
                age6 =(row[5])
            if index == 7:
                age7 =(row[5])
            if index == 8:
                age8 =(row[5])
            if index == 9:
                age9 =(row[5])
            if index == 18:
                age10 =(row[5])
            if index == 19:
                age11 =(row[5])
            if index == 20:
                age12 =(row[5])
            if index == 21:
                age13 =(row[5])
            if index == 22:
                age14 =(row[5])
            if index == 23:
                age15 =(row[5])
            if index == 24:
                age16 =(row[5])
            if index == 25:
                age17 =(row[5])
            if index == 26:
                age18 =(row[5])
            if index == 27:
                age19 =(row[5])
            if index == 28:
                age20 =(row[5])
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age1 = round(float(age1))
    if (int(age1) == 25 or int(age1) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[0, 'Acc'] += accdie
        df.loc[0, 'Pow'] += powdie
        df.loc[0, 'Speed'] += speeddie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age1) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[0, 'Acc'] += daccdie
        df.loc[0, 'Pow'] += dpowdie
        df.loc[0, 'Speed'] += dspeeddie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age2 = round(float(age2))
    if (int(age2) == 25 or int(age2) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[1, 'Acc'] += accdie
        df.loc[1, 'Pow'] += powdie
        df.loc[1, 'Speed'] += speeddie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age2) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[1, 'Acc'] += daccdie
        df.loc[1, 'Pow'] += dpowdie
        df.loc[1, 'Speed'] += dspeeddie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age3 = round(float(age3))
    if (int(age3) == 25 or int(age3) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[2, 'Acc'] += accdie
        df.loc[2, 'Pow'] += powdie
        df.loc[2, 'Speed'] += speeddie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age3) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[2, 'Acc'] += daccdie
        df.loc[2, 'Pow'] += dpowdie
        df.loc[2, 'Speed'] += dspeeddie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age4 = round(float(age4))
    if (int(age4) == 25 or int(age4) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[3, 'Acc'] += accdie
        df.loc[3, 'Pow'] += powdie
        df.loc[3, 'Speed'] += speeddie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age4) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[3, 'Acc'] += daccdie
        df.loc[3, 'Pow'] += dpowdie
        df.loc[3, 'Speed'] += dspeeddie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age5 = round(float(age5))
    if (int(age5) == 25 or int(age5) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[4, 'Acc'] += accdie
        df.loc[4, 'Pow'] += powdie
        df.loc[4, 'Speed'] += speeddie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age5) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[4, 'Acc'] += daccdie
        df.loc[4, 'Pow'] += dpowdie
        df.loc[4, 'Speed'] += dspeeddie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age6 = round(float(age6))
    if (int(age6) == 25 or int(age6) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[5, 'Acc'] += accdie
        df.loc[5, 'Pow'] += powdie
        df.loc[5, 'Speed'] += speeddie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age6) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[5, 'Acc'] += daccdie
        df.loc[5, 'Pow'] += dpowdie
        df.loc[5, 'Speed'] += dspeeddie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age7 = round(float(age7))
    if (int(age7) == 25 or int(age7) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[6, 'Acc'] += accdie
        df.loc[6, 'Pow'] += powdie
        df.loc[6, 'Speed'] += speeddie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age7) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[6, 'Acc'] += daccdie
        df.loc[6, 'Pow'] += dpowdie
        df.loc[6, 'Speed'] += dspeeddie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age8 = round(float(age8))
    if (int(age8) == 25 or int(age8) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[7, 'Acc'] += accdie
        df.loc[7, 'Pow'] += powdie
        df.loc[7, 'Speed'] += speeddie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age8) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[7, 'Acc'] += daccdie
        df.loc[7, 'Pow'] += dpowdie
        df.loc[7, 'Speed'] += dspeeddie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age9 = round(float(age9))
    if (int(age9) == 25 or int(age9) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[8, 'Acc'] += accdie
        df.loc[8, 'Pow'] += powdie
        df.loc[8, 'Speed'] += speeddie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age9) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[8, 'Acc'] += daccdie
        df.loc[8, 'Pow'] += dpowdie
        df.loc[8, 'Speed'] += dspeeddie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age10 = round(float(age10))
    if (int(age10) == 25 or int(age10) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[17, 'Acc'] += accdie
        df.loc[17, 'Pow'] += powdie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age10) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[17, 'Acc'] += daccdie
        df.loc[17, 'Pow'] += dpowdie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age11 = round(float(age11))
    if (int(age11) == 25 or int(age11) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[18, 'Acc'] += accdie
        df.loc[18, 'Pow'] += powdie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age11) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[18, 'Acc'] += daccdie
        df.loc[18, 'Pow'] += dpowdie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age12 = round(float(age12))
    if (int(age12) == 25 or int(age12) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[19, 'Acc'] += accdie
        df.loc[19, 'Pow'] += powdie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age12) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[19, 'Acc'] += daccdie
        df.loc[19, 'Pow'] += dpowdie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age13 = round(float(age13))
    if (int(age13) == 25 or int(age13) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[20, 'Acc'] += accdie
        df.loc[20, 'Pow'] += powdie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age13) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[20, 'Acc'] += daccdie
        df.loc[20, 'Pow'] += dpowdie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age14 = round(float(age14))
    if (int(age14) == 25 or int(age14) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[21, 'Acc'] += accdie
        df.loc[21, 'Pow'] += powdie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age14) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[21, 'Acc'] += daccdie
        df.loc[21, 'Pow'] += dpowdie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age15 = round(float(age15))
    if (int(age15) == 25 or int(age15) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[22, 'Acc'] += accdie
        df.loc[22, 'Pow'] += powdie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age15) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[22, 'Acc'] += daccdie
        df.loc[22, 'Pow'] += dpowdie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age16 = round(float(age16))
    if (int(age16) == 25 or int(age16) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[23, 'Acc'] += accdie
        df.loc[23, 'Pow'] += powdie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age16) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[23, 'Acc'] += daccdie
        df.loc[23, 'Pow'] += dpowdie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age17 = round(float(age17))
    if (int(age17) == 25 or int(age17) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[24, 'Acc'] += accdie
        df.loc[24, 'Pow'] += powdie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age17) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[24, 'Acc'] += daccdie
        df.loc[24, 'Pow'] += dpowdie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age18 = round(float(age18))
    if (int(age18) == 25 or int(age18) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[25, 'Acc'] += accdie
        df.loc[25, 'Pow'] += powdie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age18) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[25, 'Acc'] += daccdie
        df.loc[25, 'Pow'] += dpowdie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age19 = round(float(age19))
    if (int(age19) == 25 or int(age19) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[26, 'Acc'] += accdie
        df.loc[26, 'Pow'] += powdie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age19) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[26, 'Acc'] += daccdie
        df.loc[26, 'Pow'] += dpowdie
        df.to_csv("monkeysspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age20 = round(float(age20))
    if (int(age20) == 25 or int(age20) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[27, 'Acc'] += accdie
        df.loc[27, 'Pow'] += powdie
        df.to_csv("monkeysspecs.csv", index=False)
    if (int(age20) >=35):
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[27, 'Acc'] += daccdie
        df.loc[27, 'Pow'] += dpowdie
        df.to_csv("monkeysspecs.csv", index=False)
def liberty():
    import csv
    with open('libertyspecs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                age1 =(row[5])
            if index == 2:
                age2 =(row[5])
            if index == 3:
                age3 =(row[5])
            if index == 4:
                age4 =(row[5])
            if index == 5:
                age5 =(row[5])
            if index == 6:
                age6 =(row[5])
            if index == 7:
                age7 =(row[5])
            if index == 8:
                age8 =(row[5])
            if index == 9:
                age9 =(row[5])
            if index == 18:
                age10 =(row[5])
            if index == 19:
                age11 =(row[5])
            if index == 20:
                age12 =(row[5])
            if index == 21:
                age13 =(row[5])
            if index == 22:
                age14 =(row[5])
            if index == 23:
                age15 =(row[5])
            if index == 24:
                age16 =(row[5])
            if index == 25:
                age17 =(row[5])
            if index == 26:
                age18 =(row[5])
            if index == 27:
                age19 =(row[5])
            if index == 28:
                age20 =(row[5])
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age1 = round(float(age1))
    if (int(age1) == 25 or int(age1) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[0, 'Acc'] += accdie
        df.loc[0, 'Pow'] += powdie
        df.loc[0, 'Speed'] += speeddie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age1) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[0, 'Acc'] += daccdie
        df.loc[0, 'Pow'] += dpowdie
        df.loc[0, 'Speed'] += dspeeddie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age2 = round(float(age2))
    if (int(age2) == 25 or int(age2) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[1, 'Acc'] += accdie
        df.loc[1, 'Pow'] += powdie
        df.loc[1, 'Speed'] += speeddie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age2) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[1, 'Acc'] += daccdie
        df.loc[1, 'Pow'] += dpowdie
        df.loc[1, 'Speed'] += dspeeddie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age3 = round(float(age3))
    if (int(age3) == 25 or int(age3) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[2, 'Acc'] += accdie
        df.loc[2, 'Pow'] += powdie
        df.loc[2, 'Speed'] += speeddie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age3) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[2, 'Acc'] += daccdie
        df.loc[2, 'Pow'] += dpowdie
        df.loc[2, 'Speed'] += dspeeddie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age4 = round(float(age4))
    if (int(age4) == 25 or int(age4) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[3, 'Acc'] += accdie
        df.loc[3, 'Pow'] += powdie
        df.loc[3, 'Speed'] += speeddie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age4) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[3, 'Acc'] += daccdie
        df.loc[3, 'Pow'] += dpowdie
        df.loc[3, 'Speed'] += dspeeddie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age5 = round(float(age5))
    if (int(age5) == 25 or int(age5) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[4, 'Acc'] += accdie
        df.loc[4, 'Pow'] += powdie
        df.loc[4, 'Speed'] += speeddie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age5) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[4, 'Acc'] += daccdie
        df.loc[4, 'Pow'] += dpowdie
        df.loc[4, 'Speed'] += dspeeddie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age6 = round(float(age6))
    if (int(age6) == 25 or int(age6) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[5, 'Acc'] += accdie
        df.loc[5, 'Pow'] += powdie
        df.loc[5, 'Speed'] += speeddie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age6) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[5, 'Acc'] += daccdie
        df.loc[5, 'Pow'] += dpowdie
        df.loc[5, 'Speed'] += dspeeddie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age7 = round(float(age7))
    if (int(age7) == 25 or int(age7) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[6, 'Acc'] += accdie
        df.loc[6, 'Pow'] += powdie
        df.loc[6, 'Speed'] += speeddie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age7) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[6, 'Acc'] += daccdie
        df.loc[6, 'Pow'] += dpowdie
        df.loc[6, 'Speed'] += dspeeddie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age8 = round(float(age8))
    if (int(age8) == 25 or int(age8) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[7, 'Acc'] += accdie
        df.loc[7, 'Pow'] += powdie
        df.loc[7, 'Speed'] += speeddie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age8) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[7, 'Acc'] += daccdie
        df.loc[7, 'Pow'] += dpowdie
        df.loc[7, 'Speed'] += dspeeddie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age9 = round(float(age9))
    if (int(age9) == 25 or int(age9) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[8, 'Acc'] += accdie
        df.loc[8, 'Pow'] += powdie
        df.loc[8, 'Speed'] += speeddie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age9) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[8, 'Acc'] += daccdie
        df.loc[8, 'Pow'] += dpowdie
        df.loc[8, 'Speed'] += dspeeddie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age10 = round(float(age10))
    if (int(age10) == 25 or int(age10) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[17, 'Acc'] += accdie
        df.loc[17, 'Pow'] += powdie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age10) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[17, 'Acc'] += daccdie
        df.loc[17, 'Pow'] += dpowdie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age11 = round(float(age11))
    if (int(age11) == 25 or int(age11) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[18, 'Acc'] += accdie
        df.loc[18, 'Pow'] += powdie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age11) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[18, 'Acc'] += daccdie
        df.loc[18, 'Pow'] += dpowdie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age12 = round(float(age12))
    if (int(age12) == 25 or int(age12) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[19, 'Acc'] += accdie
        df.loc[19, 'Pow'] += powdie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age12) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[19, 'Acc'] += daccdie
        df.loc[19, 'Pow'] += dpowdie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age13 = round(float(age13))
    if (int(age13) == 25 or int(age13) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[20, 'Acc'] += accdie
        df.loc[20, 'Pow'] += powdie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age13) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[20, 'Acc'] += daccdie
        df.loc[20, 'Pow'] += dpowdie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age14 = round(float(age14))
    if (int(age14) == 25 or int(age14) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[21, 'Acc'] += accdie
        df.loc[21, 'Pow'] += powdie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age14) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[21, 'Acc'] += daccdie
        df.loc[21, 'Pow'] += dpowdie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age15 = round(float(age15))
    if (int(age15) == 25 or int(age15) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[22, 'Acc'] += accdie
        df.loc[22, 'Pow'] += powdie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age15) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[22, 'Acc'] += daccdie
        df.loc[22, 'Pow'] += dpowdie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age16 = round(float(age16))
    if (int(age16) == 25 or int(age16) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[23, 'Acc'] += accdie
        df.loc[23, 'Pow'] += powdie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age16) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[23, 'Acc'] += daccdie
        df.loc[23, 'Pow'] += dpowdie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age17 = round(float(age17))
    if (int(age17) == 25 or int(age17) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[24, 'Acc'] += accdie
        df.loc[24, 'Pow'] += powdie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age17) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[24, 'Acc'] += daccdie
        df.loc[24, 'Pow'] += dpowdie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age18 = round(float(age18))
    if (int(age18) == 25 or int(age18) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[25, 'Acc'] += accdie
        df.loc[25, 'Pow'] += powdie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age18) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[25, 'Acc'] += daccdie
        df.loc[25, 'Pow'] += dpowdie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age19 = round(float(age19))
    if (int(age19) == 25 or int(age19) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[26, 'Acc'] += accdie
        df.loc[26, 'Pow'] += powdie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age19) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[26, 'Acc'] += daccdie
        df.loc[26, 'Pow'] += dpowdie
        df.to_csv("libertyspecs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age20 = round(float(age20))
    if (int(age20) == 25 or int(age20) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[27, 'Acc'] += accdie
        df.loc[27, 'Pow'] += powdie
        df.to_csv("libertyspecs.csv", index=False)
    if (int(age20) >=35):
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[27, 'Acc'] += daccdie
        df.loc[27, 'Pow'] += dpowdie
        df.to_csv("libertyspecs.csv", index=False)
def sheet5():
    import csv
    with open('sheet5specs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                age1 =(row[5])
            if index == 2:
                age2 =(row[5])
            if index == 3:
                age3 =(row[5])
            if index == 4:
                age4 =(row[5])
            if index == 5:
                age5 =(row[5])
            if index == 6:
                age6 =(row[5])
            if index == 7:
                age7 =(row[5])
            if index == 8:
                age8 =(row[5])
            if index == 9:
                age9 =(row[5])
            if index == 18:
                age10 =(row[5])
            if index == 19:
                age11 =(row[5])
            if index == 20:
                age12 =(row[5])
            if index == 21:
                age13 =(row[5])
            if index == 22:
                age14 =(row[5])
            if index == 23:
                age15 =(row[5])
            if index == 24:
                age16 =(row[5])
            if index == 25:
                age17 =(row[5])
            if index == 26:
                age18 =(row[5])
            if index == 27:
                age19 =(row[5])
            if index == 28:
                age20 =(row[5])
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age1 = round(float(age1))
    if (int(age1) == 25 or int(age1) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[0, 'Acc'] += accdie
        df.loc[0, 'Pow'] += powdie
        df.loc[0, 'Speed'] += speeddie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age1) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[0, 'Acc'] += daccdie
        df.loc[0, 'Pow'] += dpowdie
        df.loc[0, 'Speed'] += dspeeddie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age2 = round(float(age2))
    if (int(age2) == 25 or int(age2) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[1, 'Acc'] += accdie
        df.loc[1, 'Pow'] += powdie
        df.loc[1, 'Speed'] += speeddie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age2) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[1, 'Acc'] += daccdie
        df.loc[1, 'Pow'] += dpowdie
        df.loc[1, 'Speed'] += dspeeddie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age3 = round(float(age3))
    if (int(age3) == 25 or int(age3) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[2, 'Acc'] += accdie
        df.loc[2, 'Pow'] += powdie
        df.loc[2, 'Speed'] += speeddie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age3) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[2, 'Acc'] += daccdie
        df.loc[2, 'Pow'] += dpowdie
        df.loc[2, 'Speed'] += dspeeddie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age4 = round(float(age4))
    if (int(age4) == 25 or int(age4) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[3, 'Acc'] += accdie
        df.loc[3, 'Pow'] += powdie
        df.loc[3, 'Speed'] += speeddie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age4) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[3, 'Acc'] += daccdie
        df.loc[3, 'Pow'] += dpowdie
        df.loc[3, 'Speed'] += dspeeddie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age5 = round(float(age5))
    if (int(age5) == 25 or int(age5) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[4, 'Acc'] += accdie
        df.loc[4, 'Pow'] += powdie
        df.loc[4, 'Speed'] += speeddie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age5) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[4, 'Acc'] += daccdie
        df.loc[4, 'Pow'] += dpowdie
        df.loc[4, 'Speed'] += dspeeddie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age6 = round(float(age6))
    if (int(age6) == 25 or int(age6) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[5, 'Acc'] += accdie
        df.loc[5, 'Pow'] += powdie
        df.loc[5, 'Speed'] += speeddie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age6) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[5, 'Acc'] += daccdie
        df.loc[5, 'Pow'] += dpowdie
        df.loc[5, 'Speed'] += dspeeddie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age7 = round(float(age7))
    if (int(age7) == 25 or int(age7) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[6, 'Acc'] += accdie
        df.loc[6, 'Pow'] += powdie
        df.loc[6, 'Speed'] += speeddie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age7) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[6, 'Acc'] += daccdie
        df.loc[6, 'Pow'] += dpowdie
        df.loc[6, 'Speed'] += dspeeddie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age8 = round(float(age8))
    if (int(age8) == 25 or int(age8) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[7, 'Acc'] += accdie
        df.loc[7, 'Pow'] += powdie
        df.loc[7, 'Speed'] += speeddie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age8) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[7, 'Acc'] += daccdie
        df.loc[7, 'Pow'] += dpowdie
        df.loc[7, 'Speed'] += dspeeddie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age9 = round(float(age9))
    if (int(age9) == 25 or int(age9) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[8, 'Acc'] += accdie
        df.loc[8, 'Pow'] += powdie
        df.loc[8, 'Speed'] += speeddie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age9) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[8, 'Acc'] += daccdie
        df.loc[8, 'Pow'] += dpowdie
        df.loc[8, 'Speed'] += dspeeddie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age10 = round(float(age10))
    if (int(age10) == 25 or int(age10) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[17, 'Acc'] += accdie
        df.loc[17, 'Pow'] += powdie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age10) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[17, 'Acc'] += daccdie
        df.loc[17, 'Pow'] += dpowdie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age11 = round(float(age11))
    if (int(age11) == 25 or int(age11) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[18, 'Acc'] += accdie
        df.loc[18, 'Pow'] += powdie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age11) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[18, 'Acc'] += daccdie
        df.loc[18, 'Pow'] += dpowdie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age12 = round(float(age12))
    if (int(age12) == 25 or int(age12) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[19, 'Acc'] += accdie
        df.loc[19, 'Pow'] += powdie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age12) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[19, 'Acc'] += daccdie
        df.loc[19, 'Pow'] += dpowdie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age13 = round(float(age13))
    if (int(age13) == 25 or int(age13) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[20, 'Acc'] += accdie
        df.loc[20, 'Pow'] += powdie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age13) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[20, 'Acc'] += daccdie
        df.loc[20, 'Pow'] += dpowdie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age14 = round(float(age14))
    if (int(age14) == 25 or int(age14) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[21, 'Acc'] += accdie
        df.loc[21, 'Pow'] += powdie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age14) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[21, 'Acc'] += daccdie
        df.loc[21, 'Pow'] += dpowdie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age15 = round(float(age15))
    if (int(age15) == 25 or int(age15) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[22, 'Acc'] += accdie
        df.loc[22, 'Pow'] += powdie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age15) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[22, 'Acc'] += daccdie
        df.loc[22, 'Pow'] += dpowdie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age16 = round(float(age16))
    if (int(age16) == 25 or int(age16) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[23, 'Acc'] += accdie
        df.loc[23, 'Pow'] += powdie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age16) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[23, 'Acc'] += daccdie
        df.loc[23, 'Pow'] += dpowdie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age17 = round(float(age17))
    if (int(age17) == 25 or int(age17) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[24, 'Acc'] += accdie
        df.loc[24, 'Pow'] += powdie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age17) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[24, 'Acc'] += daccdie
        df.loc[24, 'Pow'] += dpowdie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age18 = round(float(age18))
    if (int(age18) == 25 or int(age18) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[25, 'Acc'] += accdie
        df.loc[25, 'Pow'] += powdie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age18) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[25, 'Acc'] += daccdie
        df.loc[25, 'Pow'] += dpowdie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age19 = round(float(age19))
    if (int(age19) == 25 or int(age19) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[26, 'Acc'] += accdie
        df.loc[26, 'Pow'] += powdie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age19) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[26, 'Acc'] += daccdie
        df.loc[26, 'Pow'] += dpowdie
        df.to_csv("sheet5specs.csv", index=False)
    accdie = random.randint(0,3)
    powdie = random.randint(0,2)
    speeddie = random.randint(0,1)
    daccdie = random.randint(-3,0)
    dpowdie = random.randint(-2,0)
    dspeeddie = random.randint(-1,0)
    age20 = round(float(age20))
    if (int(age20) == 25 or int(age20) == 26):
        print ("here")
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[27, 'Acc'] += accdie
        df.loc[27, 'Pow'] += powdie
        df.to_csv("sheet5specs.csv", index=False)
    if (int(age20) >=35):
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[27, 'Acc'] += daccdie
        df.loc[27, 'Pow'] += dpowdie
        df.to_csv("sheet5specs.csv", index=False)
team = input("Team?")
if team == "blondes":
    blondes()
if team == "monkeys":
    monkeys()
if team == "manitees":
    manitees()
if team == "cheesestakes":
    cheesestakes()
if team == "liberty":
    liberty()
if team == "arches":
    arches()
if team == "knights":
    knights()
if team == "sheet 5":
    sheet5()