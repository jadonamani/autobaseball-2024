ovr = 0
age = 0
def blondes():
    import csv
    with open('blondesspecs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                time1 =(row[7])
            if index == 2:
                time2 =(row[7])
            if index == 3:
                time3 =(row[7])
            if index == 4:
                time4 =(row[7])
            if index == 5:
                time5 =(row[7])
            if index == 6:
                time6 =(row[7])
            if index == 7:
                time7 =(row[7])
            if index == 8:
                time8 =(row[7])
            if index == 9:
                time9 =(row[7])
            if index == 18:
                time10 =(row[7])
            if index == 19:
                time11 =(row[7])
            if index == 20:
                time12 =(row[7])
            if index == 21:
                time13 =(row[7])
            if index == 22:
                time14 =(row[7])
            if index == 23:
                time15 =(row[7])
            if index == 24:
                time16 =(row[7])
            if index == 25:
                time17 =(row[7])
            if index == 26:
                time18 =(row[7])
            if index == 27:
                time19 =(row[7])
            if index == 1:
                length1 =(row[8])
            if index == 2:
                length2 =(row[8])
            if index == 3:
                length3 =(row[8])
            if index == 4:
                length4 =(row[8])
            if index == 5:
                length5 =(row[8])
            if index == 6:
                length6 =(row[8])
            if index == 7:
                length7 =(row[8])
            if index == 8:
                length8 =(row[8])
            if index == 9:
                length9 =(row[8])
            if index == 18:
                length10 =(row[8])
            if index == 19:
                length11 =(row[8])
            if index == 20:
                length12 =(row[8])
            if index == 21:
                length13 =(row[8])
            if index == 22:
                length14 =(row[8])
            if index == 23:
                length15 =(row[8])
            if index == 24:
                length16 =(row[8])
            if index == 25:
                length17 =(row[8])
            if index == 26:
                length18 =(row[8])
            if index == 27:
                length19 =(row[8])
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
            if index == 1:
                ovr1 =(row[4])
            if index == 2:
                ovr2 =(row[4])
            if index == 3:
                ovr3 =(row[4])
            if index == 4:
                ovr4 =(row[4])
            if index == 5:
                ovr5 =(row[4])
            if index == 6:
                ovr6 =(row[4])
            if index == 7:
                ovr7 =(row[4])
            if index == 8:
                ovr8 =(row[4])
            if index == 9:
                ovr9 =(row[4])
            if index == 18:
                ovr10 =(row[4])
            if index == 19:
                ovr11 =(row[4])
            if index == 20:
                ovr12 =(row[4])
            if index == 21:
                ovr13 =(row[4])
            if index == 22:
                ovr14 =(row[4])
            if index == 23:
                ovr15 =(row[4])
            if index == 24:
                ovr16 =(row[4])
            if index == 25:
                ovr17 =(row[4])
            if index == 26:
                ovr18 =(row[4])
            if index == 27:
                ovr19 =(row[4])
    if time1 == length1:
        global ovr, age
        ovr = ovr1
        age = age1
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[0, 'Con'] = millions
        df.loc[0, 'Length'] = years
        df.loc[0, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time2 == length2:
        #global ovr, age
        ovr = ovr2
        age = age2
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[1, 'Con'] = millions
        df.loc[1, 'Length'] = years
        df.loc[1, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time3 == length3:
        #global ovr, age
        ovr = ovr3
        age = age3
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[2, 'Con'] = millions
        df.loc[2, 'Length'] = years
        df.loc[2, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time4 == length4:
        #global ovr, age
        ovr = ovr4
        age = age4
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[3, 'Con'] = millions
        df.loc[3, 'Length'] = years
        df.loc[3, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time5 == length5:
        #global ovr, age
        ovr = ovr5
        age = age5
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[4, 'Con'] = millions
        df.loc[4, 'Length'] = years
        df.loc[4, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time6 == length6:
        #global ovr, age
        ovr = ovr6
        age = age6
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[5, 'Con'] = millions
        df.loc[5, 'Length'] = years
        df.loc[5, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time7 == length7:
        #global ovr, age
        ovr = ovr7
        age = age7
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[6, 'Con'] = millions
        df.loc[6, 'Length'] = years
        df.loc[6, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time8 == length8:
        #global ovr, age
        ovr = ovr8
        age = age8
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[7, 'Con'] = millions
        df.loc[7, 'Length'] = years
        df.loc[7, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time9 == length9:
        #global ovr, age
        ovr = ovr9
        age = age9
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[8, 'Con'] = millions
        df.loc[8, 'Length'] = years
        df.loc[8, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time10 == length10:
        #global ovr, age
        ovr = ovr10
        age = age10
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[17, 'Con'] = millions
        df.loc[17, 'Length'] = years
        df.loc[17, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time11 == length11:
        #global ovr, age
        ovr = ovr11
        age = age11
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[18, 'Con'] = millions
        df.loc[18, 'Length'] = years
        df.loc[18, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time12 == length12:
        #global ovr, age
        ovr = ovr12
        age = age12
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[19, 'Con'] = millions
        df.loc[19, 'Length'] = years
        df.loc[19, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time13 == length13:
        #global ovr, age
        ovr = ovr13
        age = age13
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[20, 'Con'] = millions
        df.loc[20, 'Length'] = years
        df.loc[20, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time14 == length14:
        #global ovr, age
        ovr = ovr14
        age = age14
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[21, 'Con'] = millions
        df.loc[21, 'Length'] = years
        df.loc[21, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time15 == length15:
        #global ovr, age
        ovr = ovr15
        age = age15
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[22, 'Con'] = millions
        df.loc[22, 'Length'] = years
        df.loc[22, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time16 == length16:
        #global ovr, age
        ovr = ovr16
        age = age16
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[23, 'Con'] = millions
        df.loc[23, 'Length'] = years
        df.loc[23, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time17 == length17:
        #global ovr, age
        ovr = ovr17
        age = age17
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[24, 'Con'] = millions
        df.loc[24, 'Length'] = years
        df.loc[24, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time18 == length18:
        #global ovr, age
        ovr = ovr18
        age = age18
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[25, 'Con'] = millions
        df.loc[25, 'Length'] = years
        df.loc[25, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
    if time19 == length19:
        #global ovr, age
        ovr = ovr19
        age = age19
        contracts()
        import pandas as pd
        df = pd.read_csv("blondesspecs.csv")
        df.loc[26, 'Con'] = millions
        df.loc[26, 'Length'] = years
        df.loc[26, 'Time'] = 0
        df.to_csv("blondesspecs.csv", index=False)
def arches():
    import csv
    with open('archesspecs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                time1 =(row[7])
            if index == 2:
                time2 =(row[7])
            if index == 3:
                time3 =(row[7])
            if index == 4:
                time4 =(row[7])
            if index == 5:
                time5 =(row[7])
            if index == 6:
                time6 =(row[7])
            if index == 7:
                time7 =(row[7])
            if index == 8:
                time8 =(row[7])
            if index == 9:
                time9 =(row[7])
            if index == 18:
                time10 =(row[7])
            if index == 19:
                time11 =(row[7])
            if index == 20:
                time12 =(row[7])
            if index == 21:
                time13 =(row[7])
            if index == 22:
                time14 =(row[7])
            if index == 23:
                time15 =(row[7])
            if index == 24:
                time16 =(row[7])
            if index == 25:
                time17 =(row[7])
            if index == 26:
                time18 =(row[7])
            if index == 27:
                time19 =(row[7])
            if index == 1:
                length1 =(row[8])
            if index == 2:
                length2 =(row[8])
            if index == 3:
                length3 =(row[8])
            if index == 4:
                length4 =(row[8])
            if index == 5:
                length5 =(row[8])
            if index == 6:
                length6 =(row[8])
            if index == 7:
                length7 =(row[8])
            if index == 8:
                length8 =(row[8])
            if index == 9:
                length9 =(row[8])
            if index == 18:
                length10 =(row[8])
            if index == 19:
                length11 =(row[8])
            if index == 20:
                length12 =(row[8])
            if index == 21:
                length13 =(row[8])
            if index == 22:
                length14 =(row[8])
            if index == 23:
                length15 =(row[8])
            if index == 24:
                length16 =(row[8])
            if index == 25:
                length17 =(row[8])
            if index == 26:
                length18 =(row[8])
            if index == 27:
                length19 =(row[8])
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
            if index == 1:
                ovr1 =(row[4])
            if index == 2:
                ovr2 =(row[4])
            if index == 3:
                ovr3 =(row[4])
            if index == 4:
                ovr4 =(row[4])
            if index == 5:
                ovr5 =(row[4])
            if index == 6:
                ovr6 =(row[4])
            if index == 7:
                ovr7 =(row[4])
            if index == 8:
                ovr8 =(row[4])
            if index == 9:
                ovr9 =(row[4])
            if index == 18:
                ovr10 =(row[4])
            if index == 19:
                ovr11 =(row[4])
            if index == 20:
                ovr12 =(row[4])
            if index == 21:
                ovr13 =(row[4])
            if index == 22:
                ovr14 =(row[4])
            if index == 23:
                ovr15 =(row[4])
            if index == 24:
                ovr16 =(row[4])
            if index == 25:
                ovr17 =(row[4])
            if index == 26:
                ovr18 =(row[4])
            if index == 27:
                ovr19 =(row[4])
    if time1 == length1:
        global ovr, age
        ovr = ovr1
        age = age1
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[0, 'Con'] = millions
        df.loc[0, 'Length'] = years
        df.loc[0, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time2 == length2:
        #global ovr, age
        ovr = ovr2
        age = age2
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[1, 'Con'] = millions
        df.loc[1, 'Length'] = years
        df.loc[1, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time3 == length3:
        #global ovr, age
        ovr = ovr3
        age = age3
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[2, 'Con'] = millions
        df.loc[2, 'Length'] = years
        df.loc[2, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time4 == length4:
        #global ovr, age
        ovr = ovr4
        age = age4
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[3, 'Con'] = millions
        df.loc[3, 'Length'] = years
        df.loc[3, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time5 == length5:
        #global ovr, age
        ovr = ovr5
        age = age5
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[4, 'Con'] = millions
        df.loc[4, 'Length'] = years
        df.loc[4, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time6 == length6:
        #global ovr, age
        ovr = ovr6
        age = age6
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[5, 'Con'] = millions
        df.loc[5, 'Length'] = years
        df.loc[5, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time7 == length7:
        #global ovr, age
        ovr = ovr7
        age = age7
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[6, 'Con'] = millions
        df.loc[6, 'Length'] = years
        df.loc[6, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time8 == length8:
        #global ovr, age
        ovr = ovr8
        age = age8
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[7, 'Con'] = millions
        df.loc[7, 'Length'] = years
        df.loc[7, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time9 == length9:
        #global ovr, age
        ovr = ovr9
        age = age9
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[8, 'Con'] = millions
        df.loc[8, 'Length'] = years
        df.loc[8, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time10 == length10:
        #global ovr, age
        ovr = ovr10
        age = age10
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[17, 'Con'] = millions
        df.loc[17, 'Length'] = years
        df.loc[17, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time11 == length11:
        #global ovr, age
        ovr = ovr11
        age = age11
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[18, 'Con'] = millions
        df.loc[18, 'Length'] = years
        df.loc[18, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time12 == length12:
        #global ovr, age
        ovr = ovr12
        age = age12
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[19, 'Con'] = millions
        df.loc[19, 'Length'] = years
        df.loc[19, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time13 == length13:
        #global ovr, age
        ovr = ovr13
        age = age13
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[20, 'Con'] = millions
        df.loc[20, 'Length'] = years
        df.loc[20, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time14 == length14:
        #global ovr, age
        ovr = ovr14
        age = age14
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[21, 'Con'] = millions
        df.loc[21, 'Length'] = years
        df.loc[21, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time15 == length15:
        #global ovr, age
        ovr = ovr15
        age = age15
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[22, 'Con'] = millions
        df.loc[22, 'Length'] = years
        df.loc[22, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time16 == length16:
        #global ovr, age
        ovr = ovr16
        age = age16
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[23, 'Con'] = millions
        df.loc[23, 'Length'] = years
        df.loc[23, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time17 == length17:
        #global ovr, age
        ovr = ovr17
        age = age17
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[24, 'Con'] = millions
        df.loc[24, 'Length'] = years
        df.loc[24, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time18 == length18:
        #global ovr, age
        ovr = ovr18
        age = age18
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[25, 'Con'] = millions
        df.loc[25, 'Length'] = years
        df.loc[25, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
    if time19 == length19:
        #global ovr, age
        ovr = ovr19
        age = age19
        contracts()
        import pandas as pd
        df = pd.read_csv("archesspecs.csv")
        df.loc[26, 'Con'] = millions
        df.loc[26, 'Length'] = years
        df.loc[26, 'Time'] = 0
        df.to_csv("archesspecs.csv", index=False)
def cheesestakes():
    import csv
    with open('cheesestakesspecs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                time1 =(row[7])
            if index == 2:
                time2 =(row[7])
            if index == 3:
                time3 =(row[7])
            if index == 4:
                time4 =(row[7])
            if index == 5:
                time5 =(row[7])
            if index == 6:
                time6 =(row[7])
            if index == 7:
                time7 =(row[7])
            if index == 8:
                time8 =(row[7])
            if index == 9:
                time9 =(row[7])
            if index == 18:
                time10 =(row[7])
            if index == 19:
                time11 =(row[7])
            if index == 20:
                time12 =(row[7])
            if index == 21:
                time13 =(row[7])
            if index == 22:
                time14 =(row[7])
            if index == 23:
                time15 =(row[7])
            if index == 24:
                time16 =(row[7])
            if index == 25:
                time17 =(row[7])
            if index == 26:
                time18 =(row[7])
            if index == 27:
                time19 =(row[7])
            if index == 1:
                length1 =(row[8])
            if index == 2:
                length2 =(row[8])
            if index == 3:
                length3 =(row[8])
            if index == 4:
                length4 =(row[8])
            if index == 5:
                length5 =(row[8])
            if index == 6:
                length6 =(row[8])
            if index == 7:
                length7 =(row[8])
            if index == 8:
                length8 =(row[8])
            if index == 9:
                length9 =(row[8])
            if index == 18:
                length10 =(row[8])
            if index == 19:
                length11 =(row[8])
            if index == 20:
                length12 =(row[8])
            if index == 21:
                length13 =(row[8])
            if index == 22:
                length14 =(row[8])
            if index == 23:
                length15 =(row[8])
            if index == 24:
                length16 =(row[8])
            if index == 25:
                length17 =(row[8])
            if index == 26:
                length18 =(row[8])
            if index == 27:
                length19 =(row[8])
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
            if index == 1:
                ovr1 =(row[4])
            if index == 2:
                ovr2 =(row[4])
            if index == 3:
                ovr3 =(row[4])
            if index == 4:
                ovr4 =(row[4])
            if index == 5:
                ovr5 =(row[4])
            if index == 6:
                ovr6 =(row[4])
            if index == 7:
                ovr7 =(row[4])
            if index == 8:
                ovr8 =(row[4])
            if index == 9:
                ovr9 =(row[4])
            if index == 18:
                ovr10 =(row[4])
            if index == 19:
                ovr11 =(row[4])
            if index == 20:
                ovr12 =(row[4])
            if index == 21:
                ovr13 =(row[4])
            if index == 22:
                ovr14 =(row[4])
            if index == 23:
                ovr15 =(row[4])
            if index == 24:
                ovr16 =(row[4])
            if index == 25:
                ovr17 =(row[4])
            if index == 26:
                ovr18 =(row[4])
            if index == 27:
                ovr19 =(row[4])
    if time1 == length1:
        global ovr, age
        ovr = ovr1
        age = age1
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[0, 'Con'] = millions
        df.loc[0, 'Length'] = years
        df.loc[0, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time2 == length2:
        #global ovr, age
        ovr = ovr2
        age = age2
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[1, 'Con'] = millions
        df.loc[1, 'Length'] = years
        df.loc[1, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time3 == length3:
        #global ovr, age
        ovr = ovr3
        age = age3
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[2, 'Con'] = millions
        df.loc[2, 'Length'] = years
        df.loc[2, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time4 == length4:
        #global ovr, age
        ovr = ovr4
        age = age4
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[3, 'Con'] = millions
        df.loc[3, 'Length'] = years
        df.loc[3, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time5 == length5:
        #global ovr, age
        ovr = ovr5
        age = age5
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[4, 'Con'] = millions
        df.loc[4, 'Length'] = years
        df.loc[4, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time6 == length6:
        #global ovr, age
        ovr = ovr6
        age = age6
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[5, 'Con'] = millions
        df.loc[5, 'Length'] = years
        df.loc[5, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time7 == length7:
        #global ovr, age
        ovr = ovr7
        age = age7
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[6, 'Con'] = millions
        df.loc[6, 'Length'] = years
        df.loc[6, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time8 == length8:
        #global ovr, age
        ovr = ovr8
        age = age8
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[7, 'Con'] = millions
        df.loc[7, 'Length'] = years
        df.loc[7, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time9 == length9:
        #global ovr, age
        ovr = ovr9
        age = age9
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[8, 'Con'] = millions
        df.loc[8, 'Length'] = years
        df.loc[8, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time10 == length10:
        #global ovr, age
        ovr = ovr10
        age = age10
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[17, 'Con'] = millions
        df.loc[17, 'Length'] = years
        df.loc[17, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time11 == length11:
        #global ovr, age
        ovr = ovr11
        age = age11
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[18, 'Con'] = millions
        df.loc[18, 'Length'] = years
        df.loc[18, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time12 == length12:
        #global ovr, age
        ovr = ovr12
        age = age12
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[19, 'Con'] = millions
        df.loc[19, 'Length'] = years
        df.loc[19, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time13 == length13:
        #global ovr, age
        ovr = ovr13
        age = age13
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[20, 'Con'] = millions
        df.loc[20, 'Length'] = years
        df.loc[20, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time14 == length14:
        #global ovr, age
        ovr = ovr14
        age = age14
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[21, 'Con'] = millions
        df.loc[21, 'Length'] = years
        df.loc[21, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time15 == length15:
        #global ovr, age
        ovr = ovr15
        age = age15
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[22, 'Con'] = millions
        df.loc[22, 'Length'] = years
        df.loc[22, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time16 == length16:
        #global ovr, age
        ovr = ovr16
        age = age16
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[23, 'Con'] = millions
        df.loc[23, 'Length'] = years
        df.loc[23, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time17 == length17:
        #global ovr, age
        ovr = ovr17
        age = age17
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[24, 'Con'] = millions
        df.loc[24, 'Length'] = years
        df.loc[24, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time18 == length18:
        #global ovr, age
        ovr = ovr18
        age = age18
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[25, 'Con'] = millions
        df.loc[25, 'Length'] = years
        df.loc[25, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
    if time19 == length19:
        #global ovr, age
        ovr = ovr19
        age = age19
        contracts()
        import pandas as pd
        df = pd.read_csv("cheesestakesspecs.csv")
        df.loc[26, 'Con'] = millions
        df.loc[26, 'Length'] = years
        df.loc[26, 'Time'] = 0
        df.to_csv("cheesestakesspecs.csv", index=False)
def knights():
    import csv
    with open('knightsspecs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                time1 =(row[7])
            if index == 2:
                time2 =(row[7])
            if index == 3:
                time3 =(row[7])
            if index == 4:
                time4 =(row[7])
            if index == 5:
                time5 =(row[7])
            if index == 6:
                time6 =(row[7])
            if index == 7:
                time7 =(row[7])
            if index == 8:
                time8 =(row[7])
            if index == 9:
                time9 =(row[7])
            if index == 18:
                time10 =(row[7])
            if index == 19:
                time11 =(row[7])
            if index == 20:
                time12 =(row[7])
            if index == 21:
                time13 =(row[7])
            if index == 22:
                time14 =(row[7])
            if index == 23:
                time15 =(row[7])
            if index == 24:
                time16 =(row[7])
            if index == 25:
                time17 =(row[7])
            if index == 26:
                time18 =(row[7])
            if index == 27:
                time19 =(row[7])
            if index == 1:
                length1 =(row[8])
            if index == 2:
                length2 =(row[8])
            if index == 3:
                length3 =(row[8])
            if index == 4:
                length4 =(row[8])
            if index == 5:
                length5 =(row[8])
            if index == 6:
                length6 =(row[8])
            if index == 7:
                length7 =(row[8])
            if index == 8:
                length8 =(row[8])
            if index == 9:
                length9 =(row[8])
            if index == 18:
                length10 =(row[8])
            if index == 19:
                length11 =(row[8])
            if index == 20:
                length12 =(row[8])
            if index == 21:
                length13 =(row[8])
            if index == 22:
                length14 =(row[8])
            if index == 23:
                length15 =(row[8])
            if index == 24:
                length16 =(row[8])
            if index == 25:
                length17 =(row[8])
            if index == 26:
                length18 =(row[8])
            if index == 27:
                length19 =(row[8])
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
            if index == 1:
                ovr1 =(row[4])
            if index == 2:
                ovr2 =(row[4])
            if index == 3:
                ovr3 =(row[4])
            if index == 4:
                ovr4 =(row[4])
            if index == 5:
                ovr5 =(row[4])
            if index == 6:
                ovr6 =(row[4])
            if index == 7:
                ovr7 =(row[4])
            if index == 8:
                ovr8 =(row[4])
            if index == 9:
                ovr9 =(row[4])
            if index == 18:
                ovr10 =(row[4])
            if index == 19:
                ovr11 =(row[4])
            if index == 20:
                ovr12 =(row[4])
            if index == 21:
                ovr13 =(row[4])
            if index == 22:
                ovr14 =(row[4])
            if index == 23:
                ovr15 =(row[4])
            if index == 24:
                ovr16 =(row[4])
            if index == 25:
                ovr17 =(row[4])
            if index == 26:
                ovr18 =(row[4])
            if index == 27:
                ovr19 =(row[4])
    if time1 == length1:
        global ovr, age
        ovr = ovr1
        age = age1
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[0, 'Con'] = millions
        df.loc[0, 'Length'] = years
        df.loc[0, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time2 == length2:
        #global ovr, age
        ovr = ovr2
        age = age2
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[1, 'Con'] = millions
        df.loc[1, 'Length'] = years
        df.loc[1, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time3 == length3:
        #global ovr, age
        ovr = ovr3
        age = age3
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[2, 'Con'] = millions
        df.loc[2, 'Length'] = years
        df.loc[2, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time4 == length4:
        #global ovr, age
        ovr = ovr4
        age = age4
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[3, 'Con'] = millions
        df.loc[3, 'Length'] = years
        df.loc[3, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time5 == length5:
        #global ovr, age
        ovr = ovr5
        age = age5
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[4, 'Con'] = millions
        df.loc[4, 'Length'] = years
        df.loc[4, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time6 == length6:
        #global ovr, age
        ovr = ovr6
        age = age6
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[5, 'Con'] = millions
        df.loc[5, 'Length'] = years
        df.loc[5, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time7 == length7:
        #global ovr, age
        ovr = ovr7
        age = age7
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[6, 'Con'] = millions
        df.loc[6, 'Length'] = years
        df.loc[6, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time8 == length8:
        #global ovr, age
        ovr = ovr8
        age = age8
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[7, 'Con'] = millions
        df.loc[7, 'Length'] = years
        df.loc[7, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time9 == length9:
        #global ovr, age
        ovr = ovr9
        age = age9
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[8, 'Con'] = millions
        df.loc[8, 'Length'] = years
        df.loc[8, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time10 == length10:
        #global ovr, age
        ovr = ovr10
        age = age10
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[17, 'Con'] = millions
        df.loc[17, 'Length'] = years
        df.loc[17, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time11 == length11:
        #global ovr, age
        ovr = ovr11
        age = age11
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[18, 'Con'] = millions
        df.loc[18, 'Length'] = years
        df.loc[18, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time12 == length12:
        #global ovr, age
        ovr = ovr12
        age = age12
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[19, 'Con'] = millions
        df.loc[19, 'Length'] = years
        df.loc[19, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time13 == length13:
        #global ovr, age
        ovr = ovr13
        age = age13
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[20, 'Con'] = millions
        df.loc[20, 'Length'] = years
        df.loc[20, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time14 == length14:
        #global ovr, age
        ovr = ovr14
        age = age14
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[21, 'Con'] = millions
        df.loc[21, 'Length'] = years
        df.loc[21, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time15 == length15:
        #global ovr, age
        ovr = ovr15
        age = age15
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[22, 'Con'] = millions
        df.loc[22, 'Length'] = years
        df.loc[22, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time16 == length16:
        #global ovr, age
        ovr = ovr16
        age = age16
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[23, 'Con'] = millions
        df.loc[23, 'Length'] = years
        df.loc[23, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time17 == length17:
        #global ovr, age
        ovr = ovr17
        age = age17
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[24, 'Con'] = millions
        df.loc[24, 'Length'] = years
        df.loc[24, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time18 == length18:
        #global ovr, age
        ovr = ovr18
        age = age18
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[25, 'Con'] = millions
        df.loc[25, 'Length'] = years
        df.loc[25, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
    if time19 == length19:
        #global ovr, age
        ovr = ovr19
        age = age19
        contracts()
        import pandas as pd
        df = pd.read_csv("knightsspecs.csv")
        df.loc[26, 'Con'] = millions
        df.loc[26, 'Length'] = years
        df.loc[26, 'Time'] = 0
        df.to_csv("knightsspecs.csv", index=False)
def manitees():
    import csv
    with open('maniteesspecs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                time1 =(row[7])
            if index == 2:
                time2 =(row[7])
            if index == 3:
                time3 =(row[7])
            if index == 4:
                time4 =(row[7])
            if index == 5:
                time5 =(row[7])
            if index == 6:
                time6 =(row[7])
            if index == 7:
                time7 =(row[7])
            if index == 8:
                time8 =(row[7])
            if index == 9:
                time9 =(row[7])
            if index == 18:
                time10 =(row[7])
            if index == 19:
                time11 =(row[7])
            if index == 20:
                time12 =(row[7])
            if index == 21:
                time13 =(row[7])
            if index == 22:
                time14 =(row[7])
            if index == 23:
                time15 =(row[7])
            if index == 24:
                time16 =(row[7])
            if index == 25:
                time17 =(row[7])
            if index == 26:
                time18 =(row[7])
            if index == 27:
                time19 =(row[7])
            if index == 28:
                time20 =(row[7])
            if index == 1:
                length1 =(row[8])
            if index == 2:
                length2 =(row[8])
            if index == 3:
                length3 =(row[8])
            if index == 4:
                length4 =(row[8])
            if index == 5:
                length5 =(row[8])
            if index == 6:
                length6 =(row[8])
            if index == 7:
                length7 =(row[8])
            if index == 8:
                length8 =(row[8])
            if index == 9:
                length9 =(row[8])
            if index == 18:
                length10 =(row[8])
            if index == 19:
                length11 =(row[8])
            if index == 20:
                length12 =(row[8])
            if index == 21:
                length13 =(row[8])
            if index == 22:
                length14 =(row[8])
            if index == 23:
                length15 =(row[8])
            if index == 24:
                length16 =(row[8])
            if index == 25:
                length17 =(row[8])
            if index == 26:
                length18 =(row[8])
            if index == 27:
                length19 =(row[8])
            if index == 28:
                length20 =(row[8])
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
            if index == 1:
                ovr1 =(row[4])
            if index == 2:
                ovr2 =(row[4])
            if index == 3:
                ovr3 =(row[4])
            if index == 4:
                ovr4 =(row[4])
            if index == 5:
                ovr5 =(row[4])
            if index == 6:
                ovr6 =(row[4])
            if index == 7:
                ovr7 =(row[4])
            if index == 8:
                ovr8 =(row[4])
            if index == 9:
                ovr9 =(row[4])
            if index == 18:
                ovr10 =(row[4])
            if index == 19:
                ovr11 =(row[4])
            if index == 20:
                ovr12 =(row[4])
            if index == 21:
                ovr13 =(row[4])
            if index == 22:
                ovr14 =(row[4])
            if index == 23:
                ovr15 =(row[4])
            if index == 24:
                ovr16 =(row[4])
            if index == 25:
                ovr17 =(row[4])
            if index == 26:
                ovr18 =(row[4])
            if index == 27:
                ovr19 =(row[4])
            if index == 28:
                ovr20 =(row[4])
    if time1 == length1:
        global ovr, age
        ovr = ovr1
        age = age1
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[0, 'Con'] = millions
        df.loc[0, 'Length'] = years
        df.loc[0, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time2 == length2:
        #global ovr, age
        ovr = ovr2
        age = age2
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[1, 'Con'] = millions
        df.loc[1, 'Length'] = years
        df.loc[1, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time3 == length3:
        #global ovr, age
        ovr = ovr3
        age = age3
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[2, 'Con'] = millions
        df.loc[2, 'Length'] = years
        df.loc[2, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time4 == length4:
        #global ovr, age
        ovr = ovr4
        age = age4
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[3, 'Con'] = millions
        df.loc[3, 'Length'] = years
        df.loc[3, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time5 == length5:
        #global ovr, age
        ovr = ovr5
        age = age5
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[4, 'Con'] = millions
        df.loc[4, 'Length'] = years
        df.loc[4, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time6 == length6:
        #global ovr, age
        ovr = ovr6
        age = age6
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[5, 'Con'] = millions
        df.loc[5, 'Length'] = years
        df.loc[5, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time7 == length7:
        #global ovr, age
        ovr = ovr7
        age = age7
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[6, 'Con'] = millions
        df.loc[6, 'Length'] = years
        df.loc[6, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time8 == length8:
        #global ovr, age
        ovr = ovr8
        age = age8
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[7, 'Con'] = millions
        df.loc[7, 'Length'] = years
        df.loc[7, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time9 == length9:
        #global ovr, age
        ovr = ovr9
        age = age9
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[8, 'Con'] = millions
        df.loc[8, 'Length'] = years
        df.loc[8, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time10 == length10:
        #global ovr, age
        ovr = ovr10
        age = age10
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[17, 'Con'] = millions
        df.loc[17, 'Length'] = years
        df.loc[17, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time11 == length11:
        #global ovr, age
        ovr = ovr11
        age = age11
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[18, 'Con'] = millions
        df.loc[18, 'Length'] = years
        df.loc[18, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time12 == length12:
        #global ovr, age
        ovr = ovr12
        age = age12
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[19, 'Con'] = millions
        df.loc[19, 'Length'] = years
        df.loc[19, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time13 == length13:
        #global ovr, age
        ovr = ovr13
        age = age13
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[20, 'Con'] = millions
        df.loc[20, 'Length'] = years
        df.loc[20, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time14 == length14:
        #global ovr, age
        ovr = ovr14
        age = age14
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[21, 'Con'] = millions
        df.loc[21, 'Length'] = years
        df.loc[21, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time15 == length15:
        #global ovr, age
        ovr = ovr15
        age = age15
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[22, 'Con'] = millions
        df.loc[22, 'Length'] = years
        df.loc[22, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time16 == length16:
        #global ovr, age
        ovr = ovr16
        age = age16
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[23, 'Con'] = millions
        df.loc[23, 'Length'] = years
        df.loc[23, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time17 == length17:
        #global ovr, age
        ovr = ovr17
        age = age17
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[24, 'Con'] = millions
        df.loc[24, 'Length'] = years
        df.loc[24, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time18 == length18:
        #global ovr, age
        ovr = ovr18
        age = age18
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[25, 'Con'] = millions
        df.loc[25, 'Length'] = years
        df.loc[25, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time19 == length19:
        #global ovr, age
        ovr = ovr19
        age = age19
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[26, 'Con'] = millions
        df.loc[26, 'Length'] = years
        df.loc[26, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
    if time20 == length20:
        #global ovr, age
        ovr = ovr20
        age = age20
        contracts()
        import pandas as pd
        df = pd.read_csv("maniteesspecs.csv")
        df.loc[27, 'Con'] = millions
        df.loc[27, 'Length'] = years
        df.loc[27, 'Time'] = 0
        df.to_csv("maniteesspecs.csv", index=False)
def monkeys():
    import csv
    with open('monkeysspecs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                time1 =(row[7])
            if index == 2:
                time2 =(row[7])
            if index == 3:
                time3 =(row[7])
            if index == 4:
                time4 =(row[7])
            if index == 5:
                time5 =(row[7])
            if index == 6:
                time6 =(row[7])
            if index == 7:
                time7 =(row[7])
            if index == 8:
                time8 =(row[7])
            if index == 9:
                time9 =(row[7])
            if index == 18:
                time10 =(row[7])
            if index == 19:
                time11 =(row[7])
            if index == 20:
                time12 =(row[7])
            if index == 21:
                time13 =(row[7])
            if index == 22:
                time14 =(row[7])
            if index == 23:
                time15 =(row[7])
            if index == 24:
                time16 =(row[7])
            if index == 25:
                time17 =(row[7])
            if index == 26:
                time18 =(row[7])
            if index == 27:
                time19 =(row[7])
            if index == 28:
                time20 =(row[7])
            if index == 1:
                length1 =(row[8])
            if index == 2:
                length2 =(row[8])
            if index == 3:
                length3 =(row[8])
            if index == 4:
                length4 =(row[8])
            if index == 5:
                length5 =(row[8])
            if index == 6:
                length6 =(row[8])
            if index == 7:
                length7 =(row[8])
            if index == 8:
                length8 =(row[8])
            if index == 9:
                length9 =(row[8])
            if index == 18:
                length10 =(row[8])
            if index == 19:
                length11 =(row[8])
            if index == 20:
                length12 =(row[8])
            if index == 21:
                length13 =(row[8])
            if index == 22:
                length14 =(row[8])
            if index == 23:
                length15 =(row[8])
            if index == 24:
                length16 =(row[8])
            if index == 25:
                length17 =(row[8])
            if index == 26:
                length18 =(row[8])
            if index == 27:
                length19 =(row[8])
            if index == 28:
                length20 =(row[8])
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
            if index == 1:
                ovr1 =(row[4])
            if index == 2:
                ovr2 =(row[4])
            if index == 3:
                ovr3 =(row[4])
            if index == 4:
                ovr4 =(row[4])
            if index == 5:
                ovr5 =(row[4])
            if index == 6:
                ovr6 =(row[4])
            if index == 7:
                ovr7 =(row[4])
            if index == 8:
                ovr8 =(row[4])
            if index == 9:
                ovr9 =(row[4])
            if index == 18:
                ovr10 =(row[4])
            if index == 19:
                ovr11 =(row[4])
            if index == 20:
                ovr12 =(row[4])
            if index == 21:
                ovr13 =(row[4])
            if index == 22:
                ovr14 =(row[4])
            if index == 23:
                ovr15 =(row[4])
            if index == 24:
                ovr16 =(row[4])
            if index == 25:
                ovr17 =(row[4])
            if index == 26:
                ovr18 =(row[4])
            if index == 27:
                ovr19 =(row[4])
            if index == 28:
                ovr20 =(row[4])
    if time1 == length1:
        global ovr, age
        ovr = ovr1
        age = age1
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[0, 'Con'] = millions
        df.loc[0, 'Length'] = years
        df.loc[0, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time2 == length2:
        #global ovr, age
        ovr = ovr2
        age = age2
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[1, 'Con'] = millions
        df.loc[1, 'Length'] = years
        df.loc[1, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time3 == length3:
        #global ovr, age
        ovr = ovr3
        age = age3
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[2, 'Con'] = millions
        df.loc[2, 'Length'] = years
        df.loc[2, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time4 == length4:
        #global ovr, age
        ovr = ovr4
        age = age4
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[3, 'Con'] = millions
        df.loc[3, 'Length'] = years
        df.loc[3, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time5 == length5:
        #global ovr, age
        ovr = ovr5
        age = age5
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[4, 'Con'] = millions
        df.loc[4, 'Length'] = years
        df.loc[4, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time6 == length6:
        #global ovr, age
        ovr = ovr6
        age = age6
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[5, 'Con'] = millions
        df.loc[5, 'Length'] = years
        df.loc[5, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time7 == length7:
        #global ovr, age
        ovr = ovr7
        age = age7
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[6, 'Con'] = millions
        df.loc[6, 'Length'] = years
        df.loc[6, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time8 == length8:
        #global ovr, age
        ovr = ovr8
        age = age8
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[7, 'Con'] = millions
        df.loc[7, 'Length'] = years
        df.loc[7, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time9 == length9:
        #global ovr, age
        ovr = ovr9
        age = age9
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[8, 'Con'] = millions
        df.loc[8, 'Length'] = years
        df.loc[8, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time10 == length10:
        #global ovr, age
        ovr = ovr10
        age = age10
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[17, 'Con'] = millions
        df.loc[17, 'Length'] = years
        df.loc[17, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time11 == length11:
        #global ovr, age
        ovr = ovr11
        age = age11
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[18, 'Con'] = millions
        df.loc[18, 'Length'] = years
        df.loc[18, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time12 == length12:
        #global ovr, age
        ovr = ovr12
        age = age12
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[19, 'Con'] = millions
        df.loc[19, 'Length'] = years
        df.loc[19, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time13 == length13:
        #global ovr, age
        ovr = ovr13
        age = age13
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[20, 'Con'] = millions
        df.loc[20, 'Length'] = years
        df.loc[20, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time14 == length14:
        #global ovr, age
        ovr = ovr14
        age = age14
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[21, 'Con'] = millions
        df.loc[21, 'Length'] = years
        df.loc[21, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time15 == length15:
        #global ovr, age
        ovr = ovr15
        age = age15
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[22, 'Con'] = millions
        df.loc[22, 'Length'] = years
        df.loc[22, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time16 == length16:
        #global ovr, age
        ovr = ovr16
        age = age16
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[23, 'Con'] = millions
        df.loc[23, 'Length'] = years
        df.loc[23, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time17 == length17:
        #global ovr, age
        ovr = ovr17
        age = age17
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[24, 'Con'] = millions
        df.loc[24, 'Length'] = years
        df.loc[24, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time18 == length18:
        #global ovr, age
        ovr = ovr18
        age = age18
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[25, 'Con'] = millions
        df.loc[25, 'Length'] = years
        df.loc[25, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time19 == length19:
        #global ovr, age
        ovr = ovr19
        age = age19
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[26, 'Con'] = millions
        df.loc[26, 'Length'] = years
        df.loc[26, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
    if time20 == length20:
        #global ovr, age
        ovr = ovr20
        age = age20
        contracts()
        import pandas as pd
        df = pd.read_csv("monkeysspecs.csv")
        df.loc[27, 'Con'] = millions
        df.loc[27, 'Length'] = years
        df.loc[27, 'Time'] = 0
        df.to_csv("monkeysspecs.csv", index=False)
def liberty():
    import csv
    with open('libertyspecs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                time1 =(row[7])
            if index == 2:
                time2 =(row[7])
            if index == 3:
                time3 =(row[7])
            if index == 4:
                time4 =(row[7])
            if index == 5:
                time5 =(row[7])
            if index == 6:
                time6 =(row[7])
            if index == 7:
                time7 =(row[7])
            if index == 8:
                time8 =(row[7])
            if index == 9:
                time9 =(row[7])
            if index == 18:
                time10 =(row[7])
            if index == 19:
                time11 =(row[7])
            if index == 20:
                time12 =(row[7])
            if index == 21:
                time13 =(row[7])
            if index == 22:
                time14 =(row[7])
            if index == 23:
                time15 =(row[7])
            if index == 24:
                time16 =(row[7])
            if index == 25:
                time17 =(row[7])
            if index == 26:
                time18 =(row[7])
            if index == 27:
                time19 =(row[7])
            if index == 28:
                time20 =(row[7])
            if index == 1:
                length1 =(row[8])
            if index == 2:
                length2 =(row[8])
            if index == 3:
                length3 =(row[8])
            if index == 4:
                length4 =(row[8])
            if index == 5:
                length5 =(row[8])
            if index == 6:
                length6 =(row[8])
            if index == 7:
                length7 =(row[8])
            if index == 8:
                length8 =(row[8])
            if index == 9:
                length9 =(row[8])
            if index == 18:
                length10 =(row[8])
            if index == 19:
                length11 =(row[8])
            if index == 20:
                length12 =(row[8])
            if index == 21:
                length13 =(row[8])
            if index == 22:
                length14 =(row[8])
            if index == 23:
                length15 =(row[8])
            if index == 24:
                length16 =(row[8])
            if index == 25:
                length17 =(row[8])
            if index == 26:
                length18 =(row[8])
            if index == 27:
                length19 =(row[8])
            if index == 28:
                length20 =(row[8])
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
            if index == 1:
                ovr1 =(row[4])
            if index == 2:
                ovr2 =(row[4])
            if index == 3:
                ovr3 =(row[4])
            if index == 4:
                ovr4 =(row[4])
            if index == 5:
                ovr5 =(row[4])
            if index == 6:
                ovr6 =(row[4])
            if index == 7:
                ovr7 =(row[4])
            if index == 8:
                ovr8 =(row[4])
            if index == 9:
                ovr9 =(row[4])
            if index == 18:
                ovr10 =(row[4])
            if index == 19:
                ovr11 =(row[4])
            if index == 20:
                ovr12 =(row[4])
            if index == 21:
                ovr13 =(row[4])
            if index == 22:
                ovr14 =(row[4])
            if index == 23:
                ovr15 =(row[4])
            if index == 24:
                ovr16 =(row[4])
            if index == 25:
                ovr17 =(row[4])
            if index == 26:
                ovr18 =(row[4])
            if index == 27:
                ovr19 =(row[4])
            if index == 28:
                ovr20 =(row[4])
    if time1 == length1:
        global ovr, age
        ovr = ovr1
        age = age1
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[0, 'Con'] = millions
        df.loc[0, 'Length'] = years
        df.loc[0, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time2 == length2:
        #global ovr, age
        ovr = ovr2
        age = age2
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[1, 'Con'] = millions
        df.loc[1, 'Length'] = years
        df.loc[1, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time3 == length3:
        #global ovr, age
        ovr = ovr3
        age = age3
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[2, 'Con'] = millions
        df.loc[2, 'Length'] = years
        df.loc[2, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time4 == length4:
        #global ovr, age
        ovr = ovr4
        age = age4
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[3, 'Con'] = millions
        df.loc[3, 'Length'] = years
        df.loc[3, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time5 == length5:
        #global ovr, age
        ovr = ovr5
        age = age5
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[4, 'Con'] = millions
        df.loc[4, 'Length'] = years
        df.loc[4, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time6 == length6:
        #global ovr, age
        ovr = ovr6
        age = age6
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[5, 'Con'] = millions
        df.loc[5, 'Length'] = years
        df.loc[5, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time7 == length7:
        #global ovr, age
        ovr = ovr7
        age = age7
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[6, 'Con'] = millions
        df.loc[6, 'Length'] = years
        df.loc[6, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time8 == length8:
        #global ovr, age
        ovr = ovr8
        age = age8
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[7, 'Con'] = millions
        df.loc[7, 'Length'] = years
        df.loc[7, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time9 == length9:
        #global ovr, age
        ovr = ovr9
        age = age9
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[8, 'Con'] = millions
        df.loc[8, 'Length'] = years
        df.loc[8, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time10 == length10:
        #global ovr, age
        ovr = ovr10
        age = age10
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[17, 'Con'] = millions
        df.loc[17, 'Length'] = years
        df.loc[17, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time11 == length11:
        #global ovr, age
        ovr = ovr11
        age = age11
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[18, 'Con'] = millions
        df.loc[18, 'Length'] = years
        df.loc[18, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time12 == length12:
        #global ovr, age
        ovr = ovr12
        age = age12
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[19, 'Con'] = millions
        df.loc[19, 'Length'] = years
        df.loc[19, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time13 == length13:
        #global ovr, age
        ovr = ovr13
        age = age13
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[20, 'Con'] = millions
        df.loc[20, 'Length'] = years
        df.loc[20, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time14 == length14:
        #global ovr, age
        ovr = ovr14
        age = age14
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[21, 'Con'] = millions
        df.loc[21, 'Length'] = years
        df.loc[21, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time15 == length15:
        #global ovr, age
        ovr = ovr15
        age = age15
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[22, 'Con'] = millions
        df.loc[22, 'Length'] = years
        df.loc[22, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time16 == length16:
        #global ovr, age
        ovr = ovr16
        age = age16
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[23, 'Con'] = millions
        df.loc[23, 'Length'] = years
        df.loc[23, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time17 == length17:
        #global ovr, age
        ovr = ovr17
        age = age17
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[24, 'Con'] = millions
        df.loc[24, 'Length'] = years
        df.loc[24, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time18 == length18:
        #global ovr, age
        ovr = ovr18
        age = age18
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[25, 'Con'] = millions
        df.loc[25, 'Length'] = years
        df.loc[25, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time19 == length19:
        #global ovr, age
        ovr = ovr19
        age = age19
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[26, 'Con'] = millions
        df.loc[26, 'Length'] = years
        df.loc[26, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
    if time20 == length20:
        #global ovr, age
        ovr = ovr20
        age = age20
        contracts()
        import pandas as pd
        df = pd.read_csv("libertyspecs.csv")
        df.loc[27, 'Con'] = millions
        df.loc[27, 'Length'] = years
        df.loc[27, 'Time'] = 0
        df.to_csv("libertyspecs.csv", index=False)
def sheet5():
    import csv
    with open('sheet5specs.csv') as test:
        csv_reader = csv.reader(test)
        for index, row in enumerate(csv_reader):
            if index == 1:
                time1 =(row[7])
            if index == 2:
                time2 =(row[7])
            if index == 3:
                time3 =(row[7])
            if index == 4:
                time4 =(row[7])
            if index == 5:
                time5 =(row[7])
            if index == 6:
                time6 =(row[7])
            if index == 7:
                time7 =(row[7])
            if index == 8:
                time8 =(row[7])
            if index == 9:
                time9 =(row[7])
            if index == 18:
                time10 =(row[7])
            if index == 19:
                time11 =(row[7])
            if index == 20:
                time12 =(row[7])
            if index == 21:
                time13 =(row[7])
            if index == 22:
                time14 =(row[7])
            if index == 23:
                time15 =(row[7])
            if index == 24:
                time16 =(row[7])
            if index == 25:
                time17 =(row[7])
            if index == 26:
                time18 =(row[7])
            if index == 27:
                time19 =(row[7])
            if index == 28:
                time20 =(row[7])
            if index == 1:
                length1 =(row[8])
            if index == 2:
                length2 =(row[8])
            if index == 3:
                length3 =(row[8])
            if index == 4:
                length4 =(row[8])
            if index == 5:
                length5 =(row[8])
            if index == 6:
                length6 =(row[8])
            if index == 7:
                length7 =(row[8])
            if index == 8:
                length8 =(row[8])
            if index == 9:
                length9 =(row[8])
            if index == 18:
                length10 =(row[8])
            if index == 19:
                length11 =(row[8])
            if index == 20:
                length12 =(row[8])
            if index == 21:
                length13 =(row[8])
            if index == 22:
                length14 =(row[8])
            if index == 23:
                length15 =(row[8])
            if index == 24:
                length16 =(row[8])
            if index == 25:
                length17 =(row[8])
            if index == 26:
                length18 =(row[8])
            if index == 27:
                length19 =(row[8])
            if index == 28:
                length20 =(row[8])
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
            if index == 1:
                ovr1 =(row[4])
            if index == 2:
                ovr2 =(row[4])
            if index == 3:
                ovr3 =(row[4])
            if index == 4:
                ovr4 =(row[4])
            if index == 5:
                ovr5 =(row[4])
            if index == 6:
                ovr6 =(row[4])
            if index == 7:
                ovr7 =(row[4])
            if index == 8:
                ovr8 =(row[4])
            if index == 9:
                ovr9 =(row[4])
            if index == 18:
                ovr10 =(row[4])
            if index == 19:
                ovr11 =(row[4])
            if index == 20:
                ovr12 =(row[4])
            if index == 21:
                ovr13 =(row[4])
            if index == 22:
                ovr14 =(row[4])
            if index == 23:
                ovr15 =(row[4])
            if index == 24:
                ovr16 =(row[4])
            if index == 25:
                ovr17 =(row[4])
            if index == 26:
                ovr18 =(row[4])
            if index == 27:
                ovr19 =(row[4])
            if index == 28:
                ovr20 =(row[4])
    if time1 == length1:
        global ovr, age
        ovr = ovr1
        age = age1
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[0, 'Con'] = millions
        df.loc[0, 'Length'] = years
        df.loc[0, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time2 == length2:
        #global ovr, age
        ovr = ovr2
        age = age2
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[1, 'Con'] = millions
        df.loc[1, 'Length'] = years
        df.loc[1, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time3 == length3:
        #global ovr, age
        ovr = ovr3
        age = age3
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[2, 'Con'] = millions
        df.loc[2, 'Length'] = years
        df.loc[2, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time4 == length4:
        #global ovr, age
        ovr = ovr4
        age = age4
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[3, 'Con'] = millions
        df.loc[3, 'Length'] = years
        df.loc[3, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time5 == length5:
        #global ovr, age
        ovr = ovr5
        age = age5
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[4, 'Con'] = millions
        df.loc[4, 'Length'] = years
        df.loc[4, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time6 == length6:
        #global ovr, age
        ovr = ovr6
        age = age6
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[5, 'Con'] = millions
        df.loc[5, 'Length'] = years
        df.loc[5, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time7 == length7:
        #global ovr, age
        ovr = ovr7
        age = age7
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[6, 'Con'] = millions
        df.loc[6, 'Length'] = years
        df.loc[6, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time8 == length8:
        #global ovr, age
        ovr = ovr8
        age = age8
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[7, 'Con'] = millions
        df.loc[7, 'Length'] = years
        df.loc[7, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time9 == length9:
        #global ovr, age
        ovr = ovr9
        age = age9
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[8, 'Con'] = millions
        df.loc[8, 'Length'] = years
        df.loc[8, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time10 == length10:
        #global ovr, age
        ovr = ovr10
        age = age10
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[17, 'Con'] = millions
        df.loc[17, 'Length'] = years
        df.loc[17, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time11 == length11:
        #global ovr, age
        ovr = ovr11
        age = age11
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[18, 'Con'] = millions
        df.loc[18, 'Length'] = years
        df.loc[18, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time12 == length12:
        #global ovr, age
        ovr = ovr12
        age = age12
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[19, 'Con'] = millions
        df.loc[19, 'Length'] = years
        df.loc[19, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time13 == length13:
        #global ovr, age
        ovr = ovr13
        age = age13
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[20, 'Con'] = millions
        df.loc[20, 'Length'] = years
        df.loc[20, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time14 == length14:
        #global ovr, age
        ovr = ovr14
        age = age14
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[21, 'Con'] = millions
        df.loc[21, 'Length'] = years
        df.loc[21, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time15 == length15:
        #global ovr, age
        ovr = ovr15
        age = age15
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[22, 'Con'] = millions
        df.loc[22, 'Length'] = years
        df.loc[22, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time16 == length16:
        #global ovr, age
        ovr = ovr16
        age = age16
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[23, 'Con'] = millions
        df.loc[23, 'Length'] = years
        df.loc[23, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time17 == length17:
        #global ovr, age
        ovr = ovr17
        age = age17
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[24, 'Con'] = millions
        df.loc[24, 'Length'] = years
        df.loc[24, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time18 == length18:
        #global ovr, age
        ovr = ovr18
        age = age18
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[25, 'Con'] = millions
        df.loc[25, 'Length'] = years
        df.loc[25, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time19 == length19:
        #global ovr, age
        ovr = ovr19
        age = age19
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[26, 'Con'] = millions
        df.loc[26, 'Length'] = years
        df.loc[26, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
    if time20 == length20:
        #global ovr, age
        ovr = ovr20
        age = age20
        contracts()
        import pandas as pd
        df = pd.read_csv("sheet5specs.csv")
        df.loc[27, 'Con'] = millions
        df.loc[27, 'Length'] = years
        df.loc[27, 'Time'] = 0
        df.to_csv("sheet5specs.csv", index=False)
def contracts():
    from decimal import Decimal
    import random
    global ovr, timevalue, age
    ovr = round(float(ovr))
    age = round(float(age))
    timevalue = (int(ovr)/(int(age)+10))
    timefactor = ((45-int(age))/2)
    timefactor = round(timefactor)
    moneyvalue = (int(ovr)+int(timefactor))
    timedie = random.randrange(-2,3)
    moneydie = random.randrange(-2,3)
    def moneyoffer():
        global money
        if moneyvalue <=65:
            money = 1
        if moneyvalue >=66 and moneyvalue <=69:
            money = 2
        if moneyvalue >=70 and moneyvalue <=73:
            money = 3
        if moneyvalue >=74 and moneyvalue <=77:
            money = 4
        if moneyvalue >=78 and moneyvalue <=81:
            money = 5
        if moneyvalue >=82 and moneyvalue <=85:
            money = 6
        if moneyvalue >=86 and moneyvalue <=89:
            money = 7
        if moneyvalue >=90 and moneyvalue <=93:
            money = 8
        if moneyvalue >=94 and moneyvalue <=97:
            money = 9
        if moneyvalue >=98 and moneyvalue <=101:
            money = 10
        if moneyvalue >=102 and moneyvalue <=105:
            money = 11
        if moneyvalue >=106 and moneyvalue <=109:
            money = 12
        if moneyvalue >=110 and moneyvalue <=113:
            money = 13
    def timeoffer():
        global time
        global timevalue
        #print (timevalue)
        timevalue = round(timevalue,1)
        if Decimal(timevalue) <Decimal(1):
            time = 1
        elif Decimal(timevalue) >=Decimal(1.1) and Decimal(timevalue) <=Decimal(1.2):
            time = 2
        elif Decimal(timevalue) >=Decimal(1.3) and Decimal(timevalue) <=Decimal(1.4):
            time = 3
        elif Decimal(timevalue) >=Decimal(1.5) and Decimal(timevalue) <=Decimal(1.6):
            time = 4
        elif Decimal(timevalue) >=Decimal(1.7) and Decimal(timevalue) <=Decimal(1.8):
            time = 5
        elif Decimal(timevalue) >=Decimal(1.9) and Decimal(timevalue) <=Decimal(2.1):
            time = 6
        elif Decimal(timevalue) >=Decimal(2.1) and Decimal(timevalue) <=Decimal(2.2):
            time = 7
        elif Decimal(timevalue) >=Decimal(2.3) and Decimal(timevalue) <=Decimal(2.4):
            time = 8
        elif Decimal(timevalue) >=Decimal(2.5) and Decimal(timevalue) <=Decimal(2.6):
            time = 9
        elif Decimal(timevalue) >=Decimal(2.7) and Decimal(timevalue) <=Decimal(2.8):
            time = 10
        elif Decimal(timevalue) >=Decimal(2.9) and Decimal(timevalue) <=Decimal(3):
            time = 11
    moneyoffer()
    timeoffer()
    global millions, years
    millions = money+moneydie
    years = time+timedie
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