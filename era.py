def blondes1era():
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                innings1 =(row[17])
            if index == 1:
                runs1 =(row[18])
    #print (innings1)
    #print (runs1)
    if int(float(innings1))>0:
        era1 = int(float(runs1)) * 9 / int(float(innings1))
    else:
        era1 = 0
    formatera1 = str(era1)
    avg1 = formatera1[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[0, 'Era'] = avg1
    df.to_csv("blondes.csv", index=False)
def blondes2era():
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                innings2 =(row[17])
            if index == 2:
                runs2 =(row[18])
    #print (innings2)
    #print (runs2)
    if int(float(innings2))>0:
        era2 = int(float(runs2)) * 9 / int(float(innings2))
    else:
        era2 = 0
    formatera2 = str(era2)
    avg2 = formatera2[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[1, 'Era'] = avg2
    df.to_csv("blondes.csv", index=False)
def blondes3era():
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                innings3 =(row[17])
            if index == 3:
                runs3 =(row[18])
    #print (innings3)
    #print (runs3)
    if int(float(innings3))>0:
        era3 = int(float(runs3)) * 9 / int(float(innings3))
    else:
        era3 = 0
    formatera3 = str(era3)
    avg3 = formatera3[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[2, 'Era'] = avg3
    df.to_csv("blondes.csv", index=False)
def blondes4era():
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                innings4 =(row[17])
            if index == 4:
                runs4 =(row[18])
    #print (innings4)
    #print (runs4)
    if int(float(innings4))>0:
        era4 = int(float(runs4)) * 9 / int(float(innings4))
    else:
        era4 = 0
    formatera4 = str(era4)
    avg4 = formatera4[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[3, 'Era'] = avg4
    df.to_csv("blondes.csv", index=False)
def blondes5era():
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                innings5 =(row[17])
            if index == 5:
                runs5 =(row[18])
    #print (innings5)
    #print (runs5)
    if int(float(innings5))>0:
        era5 = int(float(runs5)) * 9 / int(float(innings5))
    else:
        era5 = 0
    formatera5 = str(era5)
    avg5 = formatera5[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[4, 'Era'] = avg5
    df.to_csv("blondes.csv", index=False)
def blondes6era():
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                innings6 =(row[17])
            if index == 6:
                runs6 =(row[18])
    #print (innings6)
    #print (runs6)
    if int(float(innings6))>0:
        era6 = int(float(runs6)) * 9 / int(float(innings6))
    else:
        era6 = 0
    formatera6 = str(era6)
    avg6 = formatera6[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[5, 'Era'] = avg6
    df.to_csv("blondes.csv", index=False)
def blondes7era():
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                innings7 =(row[17])
            if index == 7:
                runs7 =(row[18])
    #print (innings7)
    #print (runs7)
    if int(float(innings7))>0:
        era7 = int(float(runs7)) * 9 / int(float(innings7))
    else:
        era7 = 0
    formatera7 = str(era7)
    avg7 = formatera7[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[6, 'Era'] = avg7
    df.to_csv("blondes.csv", index=False)
def blondes8era():
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                innings8 =(row[17])
            if index == 8:
                runs8 =(row[18])
    #print (innings8)
    #print (runs8)
    if int(float(innings8))>0:
        era8 = int(float(runs8)) * 9 / int(float(innings8))
    else:
        era8 = 0
    formatera8 = str(era8)
    avg8 = formatera8[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[7, 'Era'] = avg8
    df.to_csv("blondes.csv", index=False)
def blondes9era():
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                innings9 =(row[17])
            if index == 9:
                runs9 =(row[18])
    #print (innings9)
    #print (runs9)
    if int(float(innings9))>0:
        era9 = int(float(runs9)) * 9 / int(float(innings9))
    else:
        era9 = 0
    formatera9 = str(era9)
    avg9 = formatera9[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[8, 'Era'] = avg9
    df.to_csv("blondes.csv", index=False)
def blondes10era():
    import csv
    with open('blondes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 10:
                innings10 =(row[17])
            if index == 10:
                runs10 =(row[18])
    #print (innings10)
    #print (runs10)
    if int(float(innings10))>0:
        era10 = int(float(runs10)) * 9 / int(float(innings10))
    else:
        era10 = 0
    formatera10 = str(era10)
    avg10 = formatera10[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("blondes.csv")
    df.loc[9, 'Era'] = avg10
    df.to_csv("blondes.csv", index=False)
def cheesestakes1era():
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                innings1 =(row[17])
            if index == 1:
                runs1 =(row[18])
    #print (innings1)
    #print (runs1)
    if int(float(innings1))>0:
        era1 = int(float(runs1)) * 9 / int(float(innings1))
    else:
        era1 = 0
    formatera1 = str(era1)
    avg1 = formatera1[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[0, 'Era'] = avg1
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes2era():
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                innings2 =(row[17])
            if index == 2:
                runs2 =(row[18])
    #print (innings2)
    #print (runs2)
    if int(float(innings2))>0:
        era2 = int(float(runs2)) * 9 / int(float(innings2))
    else:
        era2 = 0
    formatera2 = str(era2)
    avg2 = formatera2[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[1, 'Era'] = avg2
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes3era():
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                innings3 =(row[17])
            if index == 3:
                runs3 =(row[18])
    #print (innings3)
    #print (runs3)
    if int(float(innings3))>0:
        era3 = int(float(runs3)) * 9 / int(float(innings3))
    else:
        era3 = 0
    formatera3 = str(era3)
    avg3 = formatera3[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[2, 'Era'] = avg3
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes4era():
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                innings4 =(row[17])
            if index == 4:
                runs4 =(row[18])
    #print (innings4)
    #print (runs4)
    if int(float(innings4))>0:
        era4 = int(float(runs4)) * 9 / int(float(innings4))
    else:
        era4 = 0
    formatera4 = str(era4)
    avg4 = formatera4[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[3, 'Era'] = avg4
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes5era():
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                innings5 =(row[17])
            if index == 5:
                runs5 =(row[18])
    #print (innings5)
    #print (runs5)
    if int(float(innings5))>0:
        era5 = int(float(runs5)) * 9 / int(float(innings5))
    else:
        era5 = 0
    formatera5 = str(era5)
    avg5 = formatera5[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[4, 'Era'] = avg5
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes6era():
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                innings6 =(row[17])
            if index == 6:
                runs6 =(row[18])
    #print (innings6)
    #print (runs6)
    if int(float(innings6))>0:
        era6 = int(float(runs6)) * 9 / int(float(innings6))
    else:
        era6 = 0
    formatera6 = str(era6)
    avg6 = formatera6[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[5, 'Era'] = avg6
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes7era():
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                innings7 =(row[17])
            if index == 7:
                runs7 =(row[18])
    #print (innings7)
    #print (runs7)
    if int(float(innings7))>0:
        era7 = int(float(runs7)) * 9 / int(float(innings7))
    else:
        era7 = 0
    formatera7 = str(era7)
    avg7 = formatera7[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[6, 'Era'] = avg7
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes8era():
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                innings8 =(row[17])
            if index == 8:
                runs8 =(row[18])
    #print (innings8)
    #print (runs8)
    if int(float(innings8))>0:
        era8 = int(float(runs8)) * 9 / int(float(innings8))
    else:
        era8 = 0
    formatera8 = str(era8)
    avg8 = formatera8[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[7, 'Era'] = avg8
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes9era():
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                innings9 =(row[17])
            if index == 9:
                runs9 =(row[18])
    #print (innings9)
    #print (runs9)
    if int(float(innings9))>0:
        era9 = int(float(runs9)) * 9 / int(float(innings9))
    else:
        era9 = 0
    formatera9 = str(era9)
    avg9 = formatera9[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[8, 'Era'] = avg9
    df.to_csv("cheesestakes.csv", index=False)
def cheesestakes10era():
    import csv
    with open('cheesestakes.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 10:
                innings10 =(row[17])
            if index == 10:
                runs10 =(row[18])
    #print (innings10)
    #print (runs10)
    if int(float(innings10))>0:
        era10 = int(float(runs10)) * 9 / int(float(innings10))
    else:
        era10 = 0
    formatera10 = str(era10)
    avg10 = formatera10[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("cheesestakes.csv")
    df.loc[9, 'Era'] = avg10
    df.to_csv("cheesestakes.csv", index=False)
def knights1era():
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                innings1 =(row[17])
            if index == 1:
                runs1 =(row[18])
    #print (innings1)
    #print (runs1)
    if int(float(innings1))>0:
        era1 = int(float(runs1)) * 9 / int(float(innings1))
    else:
        era1 = 0
    formatera1 = str(era1)
    avg1 = formatera1[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[0, 'Era'] = avg1
    df.to_csv("knights.csv", index=False)
def knights2era():
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                innings2 =(row[17])
            if index == 2:
                runs2 =(row[18])
    #print (innings2)
    #print (runs2)
    if int(float(innings2))>0:
        era2 = int(float(runs2)) * 9 / int(float(innings2))
    else:
        era2 = 0
    formatera2 = str(era2)
    avg2 = formatera2[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[1, 'Era'] = avg2
    df.to_csv("knights.csv", index=False)
def knights3era():
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                innings3 =(row[17])
            if index == 3:
                runs3 =(row[18])
    #print (innings3)
    #print (runs3)
    if int(float(innings3))>0:
        era3 = int(float(runs3)) * 9 / int(float(innings3))
    else:
        era3 = 0
    formatera3 = str(era3)
    avg3 = formatera3[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[2, 'Era'] = avg3
    df.to_csv("knights.csv", index=False)
def knights4era():
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                innings4 =(row[17])
            if index == 4:
                runs4 =(row[18])
    #print (innings4)
    #print (runs4)
    if int(float(innings4))>0:
        era4 = int(float(runs4)) * 9 / int(float(innings4))
    else:
        era4 = 0
    formatera4 = str(era4)
    avg4 = formatera4[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[3, 'Era'] = avg4
    df.to_csv("knights.csv", index=False)
def knights5era():
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                innings5 =(row[17])
            if index == 5:
                runs5 =(row[18])
    #print (innings5)
    #print (runs5)
    if int(float(innings5))>0:
        era5 = int(float(runs5)) * 9 / int(float(innings5))
    else:
        era5 = 0
    formatera5 = str(era5)
    avg5 = formatera5[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[4, 'Era'] = avg5
    df.to_csv("knights.csv", index=False)
def knights6era():
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                innings6 =(row[17])
            if index == 6:
                runs6 =(row[18])
    #print (innings6)
    #print (runs6)
    if int(float(innings6))>0:
        era6 = int(float(runs6)) * 9 / int(float(innings6))
    else:
        era6 = 0
    formatera6 = str(era6)
    avg6 = formatera6[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[5, 'Era'] = avg6
    df.to_csv("knights.csv", index=False)
def knights7era():
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                innings7 =(row[17])
            if index == 7:
                runs7 =(row[18])
    #print (innings7)
    #print (runs7)
    if int(float(innings7))>0:
        era7 = int(float(runs7)) * 9 / int(float(innings7))
    else:
        era7 = 0
    formatera7 = str(era7)
    avg7 = formatera7[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[6, 'Era'] = avg7
    df.to_csv("knights.csv", index=False)
def knights8era():
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                innings8 =(row[17])
            if index == 8:
                runs8 =(row[18])
    #print (innings8)
    #print (runs8)
    if int(float(innings8))>0:
        era8 = int(float(runs8)) * 9 / int(float(innings8))
    else:
        era8 = 0
    formatera8 = str(era8)
    avg8 = formatera8[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[7, 'Era'] = avg8
    df.to_csv("knights.csv", index=False)
def knights9era():
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                innings9 =(row[17])
            if index == 9:
                runs9 =(row[18])
    #print (innings9)
    #print (runs9)
    if int(float(innings9))>0:
        era9 = int(float(runs9)) * 9 / int(float(innings9))
    else:
        era9 = 0
    formatera9 = str(era9)
    avg9 = formatera9[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[8, 'Era'] = avg9
    df.to_csv("knights.csv", index=False)
def knights10era():
    import csv
    with open('knights.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 10:
                innings10 =(row[17])
            if index == 10:
                runs10 =(row[18])
    #print (innings10)
    #print (runs10)
    if int(float(innings10))>0:
        era10 = int(float(runs10)) * 9 / int(float(innings10))
    else:
        era10 = 0
    formatera10 = str(era10)
    avg10 = formatera10[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("knights.csv")
    df.loc[9, 'Era'] = avg10
    df.to_csv("knights.csv", index=False)
def arches1era():
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                innings1 =(row[17])
            if index == 1:
                runs1 =(row[18])
    #print (innings1)
    #print (runs1)
    if int(float(innings1))>0:
        era1 = int(float(runs1)) * 9 / int(float(innings1))
    else:
        era1 = 0
    formatera1 = str(era1)
    avg1 = formatera1[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[0, 'Era'] = avg1
    df.to_csv("arches.csv", index=False)
def arches2era():
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                innings2 =(row[17])
            if index == 2:
                runs2 =(row[18])
    #print (innings2)
    #print (runs2)
    if int(float(innings2))>0:
        era2 = int(float(runs2)) * 9 / int(float(innings2))
    else:
        era2 = 0
    formatera2 = str(era2)
    avg2 = formatera2[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[1, 'Era'] = avg2
    df.to_csv("arches.csv", index=False)
def arches3era():
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                innings3 =(row[17])
            if index == 3:
                runs3 =(row[18])
    #print (innings3)
    #print (runs3)
    if int(float(innings3))>0:
        era3 = int(float(runs3)) * 9 / int(float(innings3))
    else:
        era3 = 0
    formatera3 = str(era3)
    avg3 = formatera3[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[2, 'Era'] = avg3
    df.to_csv("arches.csv", index=False)
def arches4era():
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                innings4 =(row[17])
            if index == 4:
                runs4 =(row[18])
    #print (innings4)
    #print (runs4)
    if int(float(innings4))>0:
        era4 = int(float(runs4)) * 9 / int(float(innings4))
    else:
        era4 = 0
    formatera4 = str(era4)
    avg4 = formatera4[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[3, 'Era'] = avg4
    df.to_csv("arches.csv", index=False)
def arches5era():
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                innings5 =(row[17])
            if index == 5:
                runs5 =(row[18])
    #print (innings5)
    #print (runs5)
    if int(float(innings5))>0:
        era5 = int(float(runs5)) * 9 / int(float(innings5))
    else:
        era5 = 0
    formatera5 = str(era5)
    avg5 = formatera5[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[4, 'Era'] = avg5
    df.to_csv("arches.csv", index=False)
def arches6era():
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                innings6 =(row[17])
            if index == 6:
                runs6 =(row[18])
    #print (innings6)
    #print (runs6)
    if int(float(innings6))>0:
        era6 = int(float(runs6)) * 9 / int(float(innings6))
    else:
        era6 = 0
    formatera6 = str(era6)
    avg6 = formatera6[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[5, 'Era'] = avg6
    df.to_csv("arches.csv", index=False)
def arches7era():
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                innings7 =(row[17])
            if index == 7:
                runs7 =(row[18])
    #print (innings7)
    #print (runs7)
    if int(float(innings7))>0:
        era7 = int(float(runs7)) * 9 / int(float(innings7))
    else:
        era7 = 0
    formatera7 = str(era7)
    avg7 = formatera7[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[6, 'Era'] = avg7
    df.to_csv("arches.csv", index=False)
def arches8era():
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                innings8 =(row[17])
            if index == 8:
                runs8 =(row[18])
    #print (innings8)
    #print (runs8)
    if int(float(innings8))>0:
        era8 = int(float(runs8)) * 9 / int(float(innings8))
    else:
        era8 = 0
    formatera8 = str(era8)
    avg8 = formatera8[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[7, 'Era'] = avg8
    df.to_csv("arches.csv", index=False)
def arches9era():
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                innings9 =(row[17])
            if index == 9:
                runs9 =(row[18])
    #print (innings9)
    #print (runs9)
    if int(float(innings9))>0:
        era9 = int(float(runs9)) * 9 / int(float(innings9))
    else:
        era9 = 0
    formatera9 = str(era9)
    avg9 = formatera9[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[8, 'Era'] = avg9
    df.to_csv("arches.csv", index=False)
def arches10era():
    import csv
    with open('arches.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 10:
                innings10 =(row[17])
            if index == 10:
                runs10 =(row[18])
    #print (innings10)
    #print (runs10)
    if int(float(innings10))>0:
        era10 = int(float(runs10)) * 9 / int(float(innings10))
    else:
        era10 = 0
    formatera10 = str(era10)
    avg10 = formatera10[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("arches.csv")
    df.loc[9, 'Era'] = avg10
    df.to_csv("arches.csv", index=False)
def monkeys1era():
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                innings1 =(row[17])
            if index == 1:
                runs1 =(row[18])
    #print (innings1)
    #print (runs1)
    if int(float(innings1))>0:
        era1 = int(float(runs1)) * 9 / int(float(innings1))
    else:
        era1 = 0
    formatera1 = str(era1)
    avg1 = formatera1[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[0, 'Era'] = avg1
    df.to_csv("monkeys.csv", index=False)
def monkeys2era():
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                innings2 =(row[17])
            if index == 2:
                runs2 =(row[18])
    #print (innings2)
    #print (runs2)
    if int(float(innings2))>0:
        era2 = int(float(runs2)) * 9 / int(float(innings2))
    else:
        era2 = 0
    formatera2 = str(era2)
    avg2 = formatera2[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[1, 'Era'] = avg2
    df.to_csv("monkeys.csv", index=False)
def monkeys3era():
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                innings3 =(row[17])
            if index == 3:
                runs3 =(row[18])
    #print (innings3)
    #print (runs3)
    if int(float(innings3))>0:
        era3 = int(float(runs3)) * 9 / int(float(innings3))
    else:
        era3 = 0
    formatera3 = str(era3)
    avg3 = formatera3[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[2, 'Era'] = avg3
    df.to_csv("monkeys.csv", index=False)
def monkeys4era():
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                innings4 =(row[17])
            if index == 4:
                runs4 =(row[18])
    #print (innings4)
    #print (runs4)
    if int(float(innings4))>0:
        era4 = int(float(runs4)) * 9 / int(float(innings4))
    else:
        era4 = 0
    formatera4 = str(era4)
    avg4 = formatera4[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[3, 'Era'] = avg4
    df.to_csv("monkeys.csv", index=False)
def monkeys5era():
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                innings5 =(row[17])
            if index == 5:
                runs5 =(row[18])
    #print (innings5)
    #print (runs5)
    if int(float(innings5))>0:
        era5 = int(float(runs5)) * 9 / int(float(innings5))
    else:
        era5 = 0
    formatera5 = str(era5)
    avg5 = formatera5[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[4, 'Era'] = avg5
    df.to_csv("monkeys.csv", index=False)
def monkeys6era():
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                innings6 =(row[17])
            if index == 6:
                runs6 =(row[18])
    #print (innings6)
    #print (runs6)
    if int(float(innings6))>0:
        era6 = int(float(runs6)) * 9 / int(float(innings6))
    else:
        era6 = 0
    formatera6 = str(era6)
    avg6 = formatera6[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[5, 'Era'] = avg6
    df.to_csv("monkeys.csv", index=False)
def monkeys7era():
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                innings7 =(row[17])
            if index == 7:
                runs7 =(row[18])
    #print (innings7)
    #print (runs7)
    if int(float(innings7))>0:
        era7 = int(float(runs7)) * 9 / int(float(innings7))
    else:
        era7 = 0
    formatera7 = str(era7)
    avg7 = formatera7[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[6, 'Era'] = avg7
    df.to_csv("monkeys.csv", index=False)
def monkeys8era():
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                innings8 =(row[17])
            if index == 8:
                runs8 =(row[18])
    #print (innings8)
    #print (runs8)
    if int(float(innings8))>0:
        era8 = int(float(runs8)) * 9 / int(float(innings8))
    else:
        era8 = 0
    formatera8 = str(era8)
    avg8 = formatera8[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[7, 'Era'] = avg8
    df.to_csv("monkeys.csv", index=False)
def monkeys9era():
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                innings9 =(row[17])
            if index == 9:
                runs9 =(row[18])
    #print (innings9)
    #print (runs9)
    if int(float(innings9))>0:
        era9 = int(float(runs9)) * 9 / int(float(innings9))
    else:
        era9 = 0
    formatera9 = str(era9)
    avg9 = formatera9[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[8, 'Era'] = avg9
    df.to_csv("monkeys.csv", index=False)
def monkeys10era():
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 10:
                innings10 =(row[17])
            if index == 10:
                runs10 =(row[18])
    #print (innings10)
    #print (runs10)
    if int(float(innings10))>0:
        era10 = int(float(runs10)) * 9 / int(float(innings10))
    else:
        era10 = 0
    formatera10 = str(era10)
    avg10 = formatera10[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[9, 'Era'] = avg10
    df.to_csv("monkeys.csv", index=False)
def monkeys11era():
    import csv
    with open('monkeys.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 11:
                innings11 =(row[17])
            if index == 11:
                runs11 =(row[18])
    #print (innings11)
    #print (runs11)
    if int(float(innings11))>0:
        era11 = int(float(runs11)) * 9 / int(float(innings11))
    else:
        era11 = 0
    formatera11 = str(era11)
    avg11 = formatera11[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("monkeys.csv")
    df.loc[10, 'Era'] = avg11
    df.to_csv("monkeys.csv", index=False)
def manitees1era():
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                innings1 =(row[17])
            if index == 1:
                runs1 =(row[18])
    #print (innings1)
    #print (runs1)
    if int(float(innings1))>0:
        era1 = int(float(runs1)) * 9 / int(float(innings1))
    else:
        era1 = 0
    formatera1 = str(era1)
    avg1 = formatera1[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[0, 'Era'] = avg1
    df.to_csv("manitees.csv", index=False)
def manitees2era():
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                innings2 =(row[17])
            if index == 2:
                runs2 =(row[18])
    #print (innings2)
    #print (runs2)
    if int(float(innings2))>0:
        era2 = int(float(runs2)) * 9 / int(float(innings2))
    else:
        era2 = 0
    formatera2 = str(era2)
    avg2 = formatera2[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[1, 'Era'] = avg2
    df.to_csv("manitees.csv", index=False)
def manitees3era():
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                innings3 =(row[17])
            if index == 3:
                runs3 =(row[18])
    #print (innings3)
    #print (runs3)
    if int(float(innings3))>0:
        era3 = int(float(runs3)) * 9 / int(float(innings3))
    else:
        era3 = 0
    formatera3 = str(era3)
    avg3 = formatera3[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[2, 'Era'] = avg3
    df.to_csv("manitees.csv", index=False)
def manitees4era():
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                innings4 =(row[17])
            if index == 4:
                runs4 =(row[18])
    #print (innings4)
    #print (runs4)
    if int(float(innings4))>0:
        era4 = int(float(runs4)) * 9 / int(float(innings4))
    else:
        era4 = 0
    formatera4 = str(era4)
    avg4 = formatera4[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[3, 'Era'] = avg4
    df.to_csv("manitees.csv", index=False)
def manitees5era():
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                innings5 =(row[17])
            if index == 5:
                runs5 =(row[18])
    #print (innings5)
    #print (runs5)
    if int(float(innings5))>0:
        era5 = int(float(runs5)) * 9 / int(float(innings5))
    else:
        era5 = 0
    formatera5 = str(era5)
    avg5 = formatera5[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[4, 'Era'] = avg5
    df.to_csv("manitees.csv", index=False)
def manitees6era():
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                innings6 =(row[17])
            if index == 6:
                runs6 =(row[18])
    #print (innings6)
    #print (runs6)
    if int(float(innings6))>0:
        era6 = int(float(runs6)) * 9 / int(float(innings6))
    else:
        era6 = 0
    formatera6 = str(era6)
    avg6 = formatera6[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[5, 'Era'] = avg6
    df.to_csv("manitees.csv", index=False)
def manitees7era():
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                innings7 =(row[17])
            if index == 7:
                runs7 =(row[18])
    #print (innings7)
    #print (runs7)
    if int(float(innings7))>0:
        era7 = int(float(runs7)) * 9 / int(float(innings7))
    else:
        era7 = 0
    formatera7 = str(era7)
    avg7 = formatera7[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[6, 'Era'] = avg7
    df.to_csv("manitees.csv", index=False)
def manitees8era():
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                innings8 =(row[17])
            if index == 8:
                runs8 =(row[18])
    #print (innings8)
    #print (runs8)
    if int(float(innings8))>0:
        era8 = int(float(runs8)) * 9 / int(float(innings8))
    else:
        era8 = 0
    formatera8 = str(era8)
    avg8 = formatera8[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[7, 'Era'] = avg8
    df.to_csv("manitees.csv", index=False)
def manitees9era():
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                innings9 =(row[17])
            if index == 9:
                runs9 =(row[18])
    #print (innings9)
    #print (runs9)
    if int(float(innings9))>0:
        era9 = int(float(runs9)) * 9 / int(float(innings9))
    else:
        era9 = 0
    formatera9 = str(era9)
    avg9 = formatera9[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[8, 'Era'] = avg9
    df.to_csv("manitees.csv", index=False)
def manitees10era():
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 10:
                innings10 =(row[17])
            if index == 10:
                runs10 =(row[18])
    #print (innings10)
    #print (runs10)
    if int(float(innings10))>0:
        era10 = int(float(runs10)) * 9 / int(float(innings10))
    else:
        era10 = 0
    formatera10 = str(era10)
    avg10 = formatera10[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[9, 'Era'] = avg10
    df.to_csv("manitees.csv", index=False)
def manitees11era():
    import csv
    with open('manitees.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 11:
                innings11 =(row[17])
            if index == 11:
                runs11 =(row[18])
    #print (innings11)
    #print (runs11)
    if int(float(innings11))>0:
        era11 = int(float(runs11)) * 9 / int(float(innings11))
    else:
        era11 = 0
    formatera11 = str(era11)
    avg11 = formatera11[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("manitees.csv")
    df.loc[10, 'Era'] = avg11
    df.to_csv("manitees.csv", index=False)
def liberty1era():
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                innings1 =(row[17])
            if index == 1:
                runs1 =(row[18])
    #print (innings1)
    #print (runs1)
    if int(float(innings1))>0:
        era1 = int(float(runs1)) * 9 / int(float(innings1))
    else:
        era1 = 0
    formatera1 = str(era1)
    avg1 = formatera1[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[0, 'Era'] = avg1
    df.to_csv("liberty.csv", index=False)
def liberty2era():
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                innings2 =(row[17])
            if index == 2:
                runs2 =(row[18])
    #print (innings2)
    #print (runs2)
    if int(float(innings2))>0:
        era2 = int(float(runs2)) * 9 / int(float(innings2))
    else:
        era2 = 0
    formatera2 = str(era2)
    avg2 = formatera2[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[1, 'Era'] = avg2
    df.to_csv("liberty.csv", index=False)
def liberty3era():
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                innings3 =(row[17])
            if index == 3:
                runs3 =(row[18])
    #print (innings3)
    #print (runs3)
    if int(float(innings3))>0:
        era3 = int(float(runs3)) * 9 / int(float(innings3))
    else:
        era3 = 0
    formatera3 = str(era3)
    avg3 = formatera3[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[2, 'Era'] = avg3
    df.to_csv("liberty.csv", index=False)
def liberty4era():
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                innings4 =(row[17])
            if index == 4:
                runs4 =(row[18])
    #print (innings4)
    #print (runs4)
    if int(float(innings4))>0:
        era4 = int(float(runs4)) * 9 / int(float(innings4))
    else:
        era4 = 0
    formatera4 = str(era4)
    avg4 = formatera4[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[3, 'Era'] = avg4
    df.to_csv("liberty.csv", index=False)
def liberty5era():
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                innings5 =(row[17])
            if index == 5:
                runs5 =(row[18])
    #print (innings5)
    #print (runs5)
    if int(float(innings5))>0:
        era5 = int(float(runs5)) * 9 / int(float(innings5))
    else:
        era5 = 0
    formatera5 = str(era5)
    avg5 = formatera5[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[4, 'Era'] = avg5
    df.to_csv("liberty.csv", index=False)
def liberty6era():
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                innings6 =(row[17])
            if index == 6:
                runs6 =(row[18])
    #print (innings6)
    #print (runs6)
    if int(float(innings6))>0:
        era6 = int(float(runs6)) * 9 / int(float(innings6))
    else:
        era6 = 0
    formatera6 = str(era6)
    avg6 = formatera6[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[5, 'Era'] = avg6
    df.to_csv("liberty.csv", index=False)
def liberty7era():
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                innings7 =(row[17])
            if index == 7:
                runs7 =(row[18])
    #print (innings7)
    #print (runs7)
    if int(float(innings7))>0:
        era7 = int(float(runs7)) * 9 / int(float(innings7))
    else:
        era7 = 0
    formatera7 = str(era7)
    avg7 = formatera7[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[6, 'Era'] = avg7
    df.to_csv("liberty.csv", index=False)
def liberty8era():
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                innings8 =(row[17])
            if index == 8:
                runs8 =(row[18])
    #print (innings8)
    #print (runs8)
    if int(float(innings8))>0:
        era8 = int(float(runs8)) * 9 / int(float(innings8))
    else:
        era8 = 0
    formatera8 = str(era8)
    avg8 = formatera8[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[7, 'Era'] = avg8
    df.to_csv("liberty.csv", index=False)
def liberty9era():
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                innings9 =(row[17])
            if index == 9:
                runs9 =(row[18])
    #print (innings9)
    #print (runs9)
    if int(float(innings9))>0:
        era9 = int(float(runs9)) * 9 / int(float(innings9))
    else:
        era9 = 0
    formatera9 = str(era9)
    avg9 = formatera9[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[8, 'Era'] = avg9
    df.to_csv("liberty.csv", index=False)
def liberty10era():
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 10:
                innings10 =(row[17])
            if index == 10:
                runs10 =(row[18])
    #print (innings10)
    #print (runs10)
    if int(float(innings10))>0:
        era10 = int(float(runs10)) * 9 / int(float(innings10))
    else:
        era10 = 0
    formatera10 = str(era10)
    avg10 = formatera10[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[9, 'Era'] = avg10
    df.to_csv("liberty.csv", index=False)
def liberty11era():
    import csv
    with open('liberty.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 11:
                innings11 =(row[17])
            if index == 11:
                runs11 =(row[18])
    #print (innings11)
    #print (runs11)
    if int(float(innings11))>0:
        era11 = int(float(runs11)) * 9 / int(float(innings11))
    else:
        era11 = 0
    formatera11 = str(era11)
    avg11 = formatera11[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("liberty.csv")
    df.loc[10, 'Era'] = avg11
    df.to_csv("liberty.csv", index=False)
def sheet51era():
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                innings1 =(row[17])
            if index == 1:
                runs1 =(row[18])
    #print (innings1)
    #print (runs1)
    if int(float(innings1))>0:
        era1 = int(float(runs1)) * 9 / int(float(innings1))
    else:
        era1 = 0
    formatera1 = str(era1)
    avg1 = formatera1[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[0, 'Era'] = avg1
    df.to_csv("sheet5.csv", index=False)
def sheet52era():
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                innings2 =(row[17])
            if index == 2:
                runs2 =(row[18])
    #print (innings2)
    #print (runs2)
    if int(float(innings2))>0:
        era2 = int(float(runs2)) * 9 / int(float(innings2))
    else:
        era2 = 0
    formatera2 = str(era2)
    avg2 = formatera2[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[1, 'Era'] = avg2
    df.to_csv("sheet5.csv", index=False)
def sheet53era():
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                innings3 =(row[17])
            if index == 3:
                runs3 =(row[18])
    #print (innings3)
    #print (runs3)
    if int(float(innings3))>0:
        era3 = int(float(runs3)) * 9 / int(float(innings3))
    else:
        era3 = 0
    formatera3 = str(era3)
    avg3 = formatera3[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[2, 'Era'] = avg3
    df.to_csv("sheet5.csv", index=False)
def sheet54era():
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                innings4 =(row[17])
            if index == 4:
                runs4 =(row[18])
    #print (innings4)
    #print (runs4)
    if int(float(innings4))>0:
        era4 = int(float(runs4)) * 9 / int(float(innings4))
    else:
        era4 = 0
    formatera4 = str(era4)
    avg4 = formatera4[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[3, 'Era'] = avg4
    df.to_csv("sheet5.csv", index=False)
def sheet55era():
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                innings5 =(row[17])
            if index == 5:
                runs5 =(row[18])
    #print (innings5)
    #print (runs5)
    if int(float(innings5))>0:
        era5 = int(float(runs5)) * 9 / int(float(innings5))
    else:
        era5 = 0
    formatera5 = str(era5)
    avg5 = formatera5[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[4, 'Era'] = avg5
    df.to_csv("sheet5.csv", index=False)
def sheet56era():
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                innings6 =(row[17])
            if index == 6:
                runs6 =(row[18])
    #print (innings6)
    #print (runs6)
    if int(float(innings6))>0:
        era6 = int(float(runs6)) * 9 / int(float(innings6))
    else:
        era6 = 0
    formatera6 = str(era6)
    avg6 = formatera6[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[5, 'Era'] = avg6
    df.to_csv("sheet5.csv", index=False)
def sheet57era():
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                innings7 =(row[17])
            if index == 7:
                runs7 =(row[18])
    #print (innings7)
    #print (runs7)
    if int(float(innings7))>0:
        era7 = int(float(runs7)) * 9 / int(float(innings7))
    else:
        era7 = 0
    formatera7 = str(era7)
    avg7 = formatera7[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[6, 'Era'] = avg7
    df.to_csv("sheet5.csv", index=False)
def sheet58era():
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                innings8 =(row[17])
            if index == 8:
                runs8 =(row[18])
    #print (innings8)
    #print (runs8)
    if int(float(innings8))>0:
        era8 = int(float(runs8)) * 9 / int(float(innings8))
    else:
        era8 = 0
    formatera8 = str(era8)
    avg8 = formatera8[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[7, 'Era'] = avg8
    df.to_csv("sheet5.csv", index=False)
def sheet59era():
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                innings9 =(row[17])
            if index == 9:
                runs9 =(row[18])
    #print (innings9)
    #print (runs9)
    if int(float(innings9))>0:
        era9 = int(float(runs9)) * 9 / int(float(innings9))
    else:
        era9 = 0
    formatera9 = str(era9)
    avg9 = formatera9[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[8, 'Era'] = avg9
    df.to_csv("sheet5.csv", index=False)
def sheet510era():
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 10:
                innings10 =(row[17])
            if index == 10:
                runs10 =(row[18])
    #print (innings10)
    #print (runs10)
    if int(float(innings10))>0:
        era10 = int(float(runs10)) * 9 / int(float(innings10))
    else:
        era10 = 0
    formatera10 = str(era10)
    avg10 = formatera10[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[9, 'Era'] = avg10
    df.to_csv("sheet5.csv", index=False)
def sheet511era():
    import csv
    with open('sheet5.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 11:
                innings11 =(row[17])
            if index == 11:
                runs11 =(row[18])
    #print (innings11)
    #print (runs11)
    if int(float(innings11))>0:
        era11 = int(float(runs11)) * 9 / int(float(innings11))
    else:
        era11 = 0
    formatera11 = str(era11)
    avg11 = formatera11[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet5.csv")
    df.loc[10, 'Era'] = avg11
    df.to_csv("sheet5.csv", index=False)
def lillies1era():
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                innings1 =(row[17])
            if index == 1:
                runs1 =(row[18])
    #print (innings1)
    #print (runs1)
    if int(float(innings1))>0:
        era1 = int(float(runs1)) * 9 / int(float(innings1))
    else:
        era1 = 0
    formatera1 = str(era1)
    avg1 = formatera1[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[0, 'Era'] = avg1
    df.to_csv("lillies.csv", index=False)
def lillies2era():
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                innings2 =(row[17])
            if index == 2:
                runs2 =(row[18])
    #print (innings2)
    #print (runs2)
    if int(float(innings2))>0:
        era2 = int(float(runs2)) * 9 / int(float(innings2))
    else:
        era2 = 0
    formatera2 = str(era2)
    avg2 = formatera2[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[1, 'Era'] = avg2
    df.to_csv("lillies.csv", index=False)
def lillies3era():
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                innings3 =(row[17])
            if index == 3:
                runs3 =(row[18])
    #print (innings3)
    #print (runs3)
    if int(float(innings3))>0:
        era3 = int(float(runs3)) * 9 / int(float(innings3))
    else:
        era3 = 0
    formatera3 = str(era3)
    avg3 = formatera3[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[2, 'Era'] = avg3
    df.to_csv("lillies.csv", index=False)
def lillies4era():
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                innings4 =(row[17])
            if index == 4:
                runs4 =(row[18])
    #print (innings4)
    #print (runs4)
    if int(float(innings4))>0:
        era4 = int(float(runs4)) * 9 / int(float(innings4))
    else:
        era4 = 0
    formatera4 = str(era4)
    avg4 = formatera4[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[3, 'Era'] = avg4
    df.to_csv("lillies.csv", index=False)
def lillies5era():
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                innings5 =(row[17])
            if index == 5:
                runs5 =(row[18])
    #print (innings5)
    #print (runs5)
    if int(float(innings5))>0:
        era5 = int(float(runs5)) * 9 / int(float(innings5))
    else:
        era5 = 0
    formatera5 = str(era5)
    avg5 = formatera5[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[4, 'Era'] = avg5
    df.to_csv("lillies.csv", index=False)
def lillies6era():
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                innings6 =(row[17])
            if index == 6:
                runs6 =(row[18])
    #print (innings6)
    #print (runs6)
    if int(float(innings6))>0:
        era6 = int(float(runs6)) * 9 / int(float(innings6))
    else:
        era6 = 0
    formatera6 = str(era6)
    avg6 = formatera6[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[5, 'Era'] = avg6
    df.to_csv("lillies.csv", index=False)
def lillies7era():
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                innings7 =(row[17])
            if index == 7:
                runs7 =(row[18])
    #print (innings7)
    #print (runs7)
    if int(float(innings7))>0:
        era7 = int(float(runs7)) * 9 / int(float(innings7))
    else:
        era7 = 0
    formatera7 = str(era7)
    avg7 = formatera7[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[6, 'Era'] = avg7
    df.to_csv("lillies.csv", index=False)
def lillies8era():
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                innings8 =(row[17])
            if index == 8:
                runs8 =(row[18])
    #print (innings8)
    #print (runs8)
    if int(float(innings8))>0:
        era8 = int(float(runs8)) * 9 / int(float(innings8))
    else:
        era8 = 0
    formatera8 = str(era8)
    avg8 = formatera8[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[7, 'Era'] = avg8
    df.to_csv("lillies.csv", index=False)
def lillies9era():
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                innings9 =(row[17])
            if index == 9:
                runs9 =(row[18])
    #print (innings9)
    #print (runs9)
    if int(float(innings9))>0:
        era9 = int(float(runs9)) * 9 / int(float(innings9))
    else:
        era9 = 0
    formatera9 = str(era9)
    avg9 = formatera9[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[8, 'Era'] = avg9
    df.to_csv("lillies.csv", index=False)
def lillies10era():
    import csv
    with open('lillies.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 10:
                innings10 =(row[17])
            if index == 10:
                runs10 =(row[18])
    #print (innings10)
    #print (runs10)
    if int(float(innings10))>0:
        era10 = int(float(runs10)) * 9 / int(float(innings10))
    else:
        era10 = 0
    formatera10 = str(era10)
    avg10 = formatera10[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("lillies.csv")
    df.loc[9, 'Era'] = avg10
    df.to_csv("lillies.csv", index=False)
def sheet41era():
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                innings1 =(row[17])
            if index == 1:
                runs1 =(row[18])
    #print (innings1)
    #print (runs1)
    if int(float(innings1))>0:
        era1 = int(float(runs1)) * 9 / int(float(innings1))
    else:
        era1 = 0
    formatera1 = str(era1)
    avg1 = formatera1[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[0, 'Era'] = avg1
    df.to_csv("sheet4.csv", index=False)
def sheet42era():
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                innings2 =(row[17])
            if index == 2:
                runs2 =(row[18])
    #print (innings2)
    #print (runs2)
    if int(float(innings2))>0:
        era2 = int(float(runs2)) * 9 / int(float(innings2))
    else:
        era2 = 0
    formatera2 = str(era2)
    avg2 = formatera2[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[1, 'Era'] = avg2
    df.to_csv("sheet4.csv", index=False)
def sheet43era():
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                innings3 =(row[17])
            if index == 3:
                runs3 =(row[18])
    #print (innings3)
    #print (runs3)
    if int(float(innings3))>0:
        era3 = int(float(runs3)) * 9 / int(float(innings3))
    else:
        era3 = 0
    formatera3 = str(era3)
    avg3 = formatera3[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[2, 'Era'] = avg3
    df.to_csv("sheet4.csv", index=False)
def sheet44era():
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                innings4 =(row[17])
            if index == 4:
                runs4 =(row[18])
    #print (innings4)
    #print (runs4)
    if int(float(innings4))>0:
        era4 = int(float(runs4)) * 9 / int(float(innings4))
    else:
        era4 = 0
    formatera4 = str(era4)
    avg4 = formatera4[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[3, 'Era'] = avg4
    df.to_csv("sheet4.csv", index=False)
def sheet45era():
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                innings5 =(row[17])
            if index == 5:
                runs5 =(row[18])
    #print (innings5)
    #print (runs5)
    if int(float(innings5))>0:
        era5 = int(float(runs5)) * 9 / int(float(innings5))
    else:
        era5 = 0
    formatera5 = str(era5)
    avg5 = formatera5[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[4, 'Era'] = avg5
    df.to_csv("sheet4.csv", index=False)
def sheet46era():
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                innings6 =(row[17])
            if index == 6:
                runs6 =(row[18])
    #print (innings6)
    #print (runs6)
    if int(float(innings6))>0:
        era6 = int(float(runs6)) * 9 / int(float(innings6))
    else:
        era6 = 0
    formatera6 = str(era6)
    avg6 = formatera6[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[5, 'Era'] = avg6
    df.to_csv("sheet4.csv", index=False)
def sheet47era():
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                innings7 =(row[17])
            if index == 7:
                runs7 =(row[18])
    #print (innings7)
    #print (runs7)
    if int(float(innings7))>0:
        era7 = int(float(runs7)) * 9 / int(float(innings7))
    else:
        era7 = 0
    formatera7 = str(era7)
    avg7 = formatera7[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[6, 'Era'] = avg7
    df.to_csv("sheet4.csv", index=False)
def sheet48era():
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                innings8 =(row[17])
            if index == 8:
                runs8 =(row[18])
    #print (innings8)
    #print (runs8)
    if int(float(innings8))>0:
        era8 = int(float(runs8)) * 9 / int(float(innings8))
    else:
        era8 = 0
    formatera8 = str(era8)
    avg8 = formatera8[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[7, 'Era'] = avg8
    df.to_csv("sheet4.csv", index=False)
def sheet49era():
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                innings9 =(row[17])
            if index == 9:
                runs9 =(row[18])
    #print (innings9)
    #print (runs9)
    if int(float(innings9))>0:
        era9 = int(float(runs9)) * 9 / int(float(innings9))
    else:
        era9 = 0
    formatera9 = str(era9)
    avg9 = formatera9[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[8, 'Era'] = avg9
    df.to_csv("sheet4.csv", index=False)
def sheet410era():
    import csv
    with open('sheet4.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 10:
                innings10 =(row[17])
            if index == 10:
                runs10 =(row[18])
    #print (innings10)
    #print (runs10)
    if int(float(innings10))>0:
        era10 = int(float(runs10)) * 9 / int(float(innings10))
    else:
        era10 = 0
    formatera10 = str(era10)
    avg10 = formatera10[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sheet4.csv")
    df.loc[9, 'Era'] = avg10
    df.to_csv("sheet4.csv", index=False)
def pheasant1era():
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                innings1 =(row[17])
            if index == 1:
                runs1 =(row[18])
    #print (innings1)
    #print (runs1)
    if int(float(innings1))>0:
        era1 = int(float(runs1)) * 9 / int(float(innings1))
    else:
        era1 = 0
    formatera1 = str(era1)
    avg1 = formatera1[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[0, 'Era'] = avg1
    df.to_csv("pheasant.csv", index=False)
def pheasant2era():
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                innings2 =(row[17])
            if index == 2:
                runs2 =(row[18])
    #print (innings2)
    #print (runs2)
    if int(float(innings2))>0:
        era2 = int(float(runs2)) * 9 / int(float(innings2))
    else:
        era2 = 0
    formatera2 = str(era2)
    avg2 = formatera2[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[1, 'Era'] = avg2
    df.to_csv("pheasant.csv", index=False)
def pheasant3era():
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                innings3 =(row[17])
            if index == 3:
                runs3 =(row[18])
    #print (innings3)
    #print (runs3)
    if int(float(innings3))>0:
        era3 = int(float(runs3)) * 9 / int(float(innings3))
    else:
        era3 = 0
    formatera3 = str(era3)
    avg3 = formatera3[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[2, 'Era'] = avg3
    df.to_csv("pheasant.csv", index=False)
def pheasant4era():
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                innings4 =(row[17])
            if index == 4:
                runs4 =(row[18])
    #print (innings4)
    #print (runs4)
    if int(float(innings4))>0:
        era4 = int(float(runs4)) * 9 / int(float(innings4))
    else:
        era4 = 0
    formatera4 = str(era4)
    avg4 = formatera4[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[3, 'Era'] = avg4
    df.to_csv("pheasant.csv", index=False)
def pheasant5era():
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                innings5 =(row[17])
            if index == 5:
                runs5 =(row[18])
    #print (innings5)
    #print (runs5)
    if int(float(innings5))>0:
        era5 = int(float(runs5)) * 9 / int(float(innings5))
    else:
        era5 = 0
    formatera5 = str(era5)
    avg5 = formatera5[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[4, 'Era'] = avg5
    df.to_csv("pheasant.csv", index=False)
def pheasant6era():
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                innings6 =(row[17])
            if index == 6:
                runs6 =(row[18])
    #print (innings6)
    #print (runs6)
    if int(float(innings6))>0:
        era6 = int(float(runs6)) * 9 / int(float(innings6))
    else:
        era6 = 0
    formatera6 = str(era6)
    avg6 = formatera6[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[5, 'Era'] = avg6
    df.to_csv("pheasant.csv", index=False)
def pheasant7era():
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                innings7 =(row[17])
            if index == 7:
                runs7 =(row[18])
    #print (innings7)
    #print (runs7)
    if int(float(innings7))>0:
        era7 = int(float(runs7)) * 9 / int(float(innings7))
    else:
        era7 = 0
    formatera7 = str(era7)
    avg7 = formatera7[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[6, 'Era'] = avg7
    df.to_csv("pheasant.csv", index=False)
def pheasant8era():
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                innings8 =(row[17])
            if index == 8:
                runs8 =(row[18])
    #print (innings8)
    #print (runs8)
    if int(float(innings8))>0:
        era8 = int(float(runs8)) * 9 / int(float(innings8))
    else:
        era8 = 0
    formatera8 = str(era8)
    avg8 = formatera8[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[7, 'Era'] = avg8
    df.to_csv("pheasant.csv", index=False)
def pheasant9era():
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                innings9 =(row[17])
            if index == 9:
                runs9 =(row[18])
    #print (innings9)
    #print (runs9)
    if int(float(innings9))>0:
        era9 = int(float(runs9)) * 9 / int(float(innings9))
    else:
        era9 = 0
    formatera9 = str(era9)
    avg9 = formatera9[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[8, 'Era'] = avg9
    df.to_csv("pheasant.csv", index=False)
def pheasant10era():
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 10:
                innings10 =(row[17])
            if index == 10:
                runs10 =(row[18])
    #print (innings10)
    #print (runs10)
    if int(float(innings10))>0:
        era10 = int(float(runs10)) * 9 / int(float(innings10))
    else:
        era10 = 0
    formatera10 = str(era10)
    avg10 = formatera10[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[9, 'Era'] = avg10
    df.to_csv("pheasant.csv", index=False)
def pheasant11era():
    import csv
    with open('pheasant.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 11:
                innings11 =(row[17])
            if index == 11:
                runs11 =(row[18])
    #print (innings11)
    #print (runs11)
    if int(float(innings11))>0:
        era11 = int(float(runs11)) * 9 / int(float(innings11))
    else:
        era11 = 0
    formatera11 = str(era11)
    avg11 = formatera11[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("pheasant.csv")
    df.loc[10, 'Era'] = avg11
    df.to_csv("pheasant.csv", index=False)
def sesames1era():
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 1:
                innings1 =(row[17])
            if index == 1:
                runs1 =(row[18])
    #print (innings1)
    #print (runs1)
    if int(float(innings1))>0:
        era1 = int(float(runs1)) * 9 / int(float(innings1))
    else:
        era1 = 0
    formatera1 = str(era1)
    avg1 = formatera1[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[0, 'Era'] = avg1
    df.to_csv("sesames.csv", index=False)
def sesames2era():
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 2:
                innings2 =(row[17])
            if index == 2:
                runs2 =(row[18])
    #print (innings2)
    #print (runs2)
    if int(float(innings2))>0:
        era2 = int(float(runs2)) * 9 / int(float(innings2))
    else:
        era2 = 0
    formatera2 = str(era2)
    avg2 = formatera2[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[1, 'Era'] = avg2
    df.to_csv("sesames.csv", index=False)
def sesames3era():
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 3:
                innings3 =(row[17])
            if index == 3:
                runs3 =(row[18])
    #print (innings3)
    #print (runs3)
    if int(float(innings3))>0:
        era3 = int(float(runs3)) * 9 / int(float(innings3))
    else:
        era3 = 0
    formatera3 = str(era3)
    avg3 = formatera3[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[2, 'Era'] = avg3
    df.to_csv("sesames.csv", index=False)
def sesames4era():
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 4:
                innings4 =(row[17])
            if index == 4:
                runs4 =(row[18])
    #print (innings4)
    #print (runs4)
    if int(float(innings4))>0:
        era4 = int(float(runs4)) * 9 / int(float(innings4))
    else:
        era4 = 0
    formatera4 = str(era4)
    avg4 = formatera4[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[3, 'Era'] = avg4
    df.to_csv("sesames.csv", index=False)
def sesames5era():
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 5:
                innings5 =(row[17])
            if index == 5:
                runs5 =(row[18])
    #print (innings5)
    #print (runs5)
    if int(float(innings5))>0:
        era5 = int(float(runs5)) * 9 / int(float(innings5))
    else:
        era5 = 0
    formatera5 = str(era5)
    avg5 = formatera5[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[4, 'Era'] = avg5
    df.to_csv("sesames.csv", index=False)
def sesames6era():
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 6:
                innings6 =(row[17])
            if index == 6:
                runs6 =(row[18])
    #print (innings6)
    #print (runs6)
    if int(float(innings6))>0:
        era6 = int(float(runs6)) * 9 / int(float(innings6))
    else:
        era6 = 0
    formatera6 = str(era6)
    avg6 = formatera6[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[5, 'Era'] = avg6
    df.to_csv("sesames.csv", index=False)
def sesames7era():
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 7:
                innings7 =(row[17])
            if index == 7:
                runs7 =(row[18])
    #print (innings7)
    #print (runs7)
    if int(float(innings7))>0:
        era7 = int(float(runs7)) * 9 / int(float(innings7))
    else:
        era7 = 0
    formatera7 = str(era7)
    avg7 = formatera7[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[6, 'Era'] = avg7
    df.to_csv("sesames.csv", index=False)
def sesames8era():
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 8:
                innings8 =(row[17])
            if index == 8:
                runs8 =(row[18])
    #print (innings8)
    #print (runs8)
    if int(float(innings8))>0:
        era8 = int(float(runs8)) * 9 / int(float(innings8))
    else:
        era8 = 0
    formatera8 = str(era8)
    avg8 = formatera8[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[7, 'Era'] = avg8
    df.to_csv("sesames.csv", index=False)
def sesames9era():
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 9:
                innings9 =(row[17])
            if index == 9:
                runs9 =(row[18])
    #print (innings9)
    #print (runs9)
    if int(float(innings9))>0:
        era9 = int(float(runs9)) * 9 / int(float(innings9))
    else:
        era9 = 0
    formatera9 = str(era9)
    avg9 = formatera9[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[8, 'Era'] = avg9
    df.to_csv("sesames.csv", index=False)
def sesames10era():
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 10:
                innings10 =(row[17])
            if index == 10:
                runs10 =(row[18])
    #print (innings10)
    #print (runs10)
    if int(float(innings10))>0:
        era10 = int(float(runs10)) * 9 / int(float(innings10))
    else:
        era10 = 0
    formatera10 = str(era10)
    avg10 = formatera10[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[9, 'Era'] = avg10
    df.to_csv("sesames.csv", index=False)
def sesames11era():
    import csv
    with open('sesames.csv') as test1:
        csv_reader = csv.reader(test1)
        for index, row in enumerate(csv_reader):
            if index == 11:
                innings11 =(row[17])
            if index == 11:
                runs11 =(row[18])
    #print (innings11)
    #print (runs11)
    if int(float(innings11))>0:
        era11 = int(float(runs11)) * 9 / int(float(innings11))
    else:
        era11 = 0
    formatera11 = str(era11)
    avg11 = formatera11[0:4]
    #print (avg1)
    import pandas as pd
    df = pd.read_csv("sesames.csv")
    df.loc[10, 'Era'] = avg11
    df.to_csv("sesames.csv", index=False)