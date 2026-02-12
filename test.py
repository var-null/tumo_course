import random 

def getDataGame_1():

    game_1 = {}
    game_1['name'] = 'Game 1'
    game_1['template'] = """It was about @Number@ @Measure_of_time@ ago when I arrived at the hospital 
    in a @Mode_of_Transportation@. The hospital is a/an @Adjective@ place, 
    there are a lot of @Adjective2@ @Noun@ here. There are nurses here who have 
    @Color@ @PartOfTheBody@. If someone wants to come into my room 
    I told them that they have to @Verb@ first. I’ve decorated my room with @Number2@ @Noun2@. 
    Today I talked to a doctor and they were wearing a @Noun3@ on their @PartOfTheBody2@. 
    I heard that all doctors @Verb2@ @Noun4@ every day for breakfast. 
    The most @Adjective3@ thing about being in the hospital is the @SillyWord@ @Noun5@ ! """ 

    dict = {}
    dict[0] = {'name':'Number', 'ask':'Number'}
    dict[1] = {'name':'Number2', 'ask':'Number'}
    dict[2] = {'name':'Measure_of_time', 'ask':'Measure of time'}
    dict[3] = {'name':'Mode_of_Transportation', 'ask':'Mode of Transportation'}
    dict[4] = {'name':'Adjective', 'ask':'Adjective'}
    dict[5] = {'name':'Adjective2', 'ask':'Adjective'}
    dict[6] = {'name':'Adjective3', 'ask':'Adjective'}    
    dict[7] = {'name':'Noun', 'ask':'Noun'}  
    dict[8] = {'name':'Noun2', 'ask':'Noun'}  
    dict[9] = {'name':'Noun3', 'ask':'Noun'}      
    dict[10] = {'name':'Noun4', 'ask':'Noun'}    
    dict[11] = {'name':'Noun5', 'ask':'Noun'}    
    dict[12] = {'name':'Verb', 'ask':'Verb'}   
    dict[13] = {'name':'Verb2', 'ask':'Verb'}  
    dict[14] = {'name':'Color', 'ask':'Color'}  
    dict[15] = {'name':'PartOfTheBody', 'ask':'Part of the Body'}      
    dict[16] = {'name':'PartOfTheBody2', 'ask':'Part of the Body'}  
    dict[17] = {'name':'SillyWord', 'ask':'Silly Word'}  

    game_1['dict'] = dict

    return game_1

def getDataGame_2():

    game_2 = {}
    game_2['name'] = 'Game 2'
    game_2['template'] = """This weekend I am going camping with @PersonName@. 
    I packed my lantern, sleeping bag, and @Noun@. I am so @AdjectiveFeeling@ to @Verb@ in a tent. 
    I am @AdjectiveFeeling2@ we might see a(n) @Animal@, I hear they’re kind of dangerous. 
    While we’re camping, we are going to hike, fish, and @Verb2@. 
    I have heard that the @Color@ lake is great for @VerbEndingInIng@. 
    Then we will @AdverbEndingInLy@ hike through the forest for @Number@ @MeasureOfTime@. 
    If I see a @Color2@ @Animal2@ while hiking, I am going to bring it home as a pet! 
    At night we will tell @Number2@ @SillyWord@ stories and roast @Noun2@ around the campfire!!""" 

    dict = {}
    dict[0] = {'name':'PersonName', 'ask':'Proper Noun (Person’s Name)'}
    dict[1] = {'name':'Noun', 'ask':'Noun'}
    dict[2] = {'name':'Noun2', 'ask':'Noun'}
    dict[3] = {'name':'AdjectiveFeeling', 'ask':'Adjective (Feeling)'}
    dict[4] = {'name':'AdjectiveFeeling2', 'ask':'Adjective (Feeling)'}
    dict[5] = {'name':'Animal', 'ask':'Animal'}
    dict[6] = {'name':'Animal2', 'ask':'Animal'}
    dict[7] = {'name':'Verb', 'ask':'Verb'}
    dict[8] = {'name':'Verb2', 'ask':'Verb'}
    dict[9] = {'name':'VerbEndingInIng', 'ask':'Verb (ending in ing)'}
    dict[10] = {'name':'AdverbEndingInLy', 'ask':'Adverb (ending in ly)'}
    dict[11] = {'name':'Color', 'ask':'Color'}
    dict[12] = {'name':'Color2', 'ask':'Color'}    
    dict[13] = {'name':'Number', 'ask':'Number'}   
    dict[14] = {'name':'Number2', 'ask':'Number'}   
    dict[15] = {'name':'MeasureOfTime', 'ask':'Measure of Time'}   
    dict[16] = {'name':'SillyWord', 'ask':'Silly Word'}  

    game_2['dict'] = dict

    return game_2

def getDataGame_3():

    game_3 = {}
    game_3['name'] = 'Game 3'
    game_3['template'] = """Dear @PersonName@, I am writing to you 
    from a @Adjective@ castle in an enchanted forest. I found myself here one day 
    after going for a ride on a @Color@ @Animal@ in @Place@. 
    There are @Adjective2@ @MagicalCreaturePlural@ and 
    @Adjective3@ @MagicalCreaturePlural2@ here! 
    In the @RoomInAHouse@ there is a pool full of @Noun@. 
    I fall asleep each night on a @Noun2@ of @NounPlural@ and dream 
    of @Adjective4@ @NounPlural2@. It feels as though I have lived here 
    for @Number@ @MeasureOfTime@. I hope one day you can visit, 
    although the only way to get here now is @VerbEndingInIng@ 
    on a @Adjective5@ @Noun5@!!""" 

    dict = {}
    dict[0] = {'name':'PersonName', 'ask':'Proper Noun (Person’s Name)'}
    dict[1] = {'name':'Adjective', 'ask':'Adjective'}
    dict[2] = {'name':'Adjective2', 'ask':'Adjective'}
    dict[3] = {'name':'Adjective3', 'ask':'Adjective'}
    dict[4] = {'name':'Adjective4', 'ask':'Adjective'}
    dict[5] = {'name':'Adjective5', 'ask':'Adjective'}
    dict[6] = {'name':'Color', 'ask':'Color'}
    dict[7] = {'name':'Animal', 'ask':'Animal'}
    dict[8] = {'name':'Place', 'ask':'Place'}
    dict[9] = {'name':'MagicalCreaturePlural', 'ask':'Magical Creature (Plural)'}
    dict[10] = {'name':'MagicalCreaturePlural2', 'ask':'Magical Creature (Plural)'}
    dict[11] = {'name':'RoomInAHouse', 'ask':'Room in a House'}
    dict[12] = {'name':'Noun', 'ask':'Noun'}
    dict[13] = {'name':'Noun2', 'ask':'Noun'}
    dict[14] = {'name':'NounPlural', 'ask':'Noun (Plural)'}
    dict[15] = {'name':'NounPlural2', 'ask':'Noun (Plural)'}
    dict[16] = {'name':'Number', 'ask':'Number'}
    dict[17] = {'name':'MeasureOfTime', 'ask':'Measure of time'}
    dict[18] = {'name':'VerbEndingInIng', 'ask':'Verb (ending in ing)'}
    dict[19] = {'name':'Noun5', 'ask':'Noun'}

    game_3['dict'] = dict

    return game_3

def getGvars():
    data = {}
    data['version'] = '1.0'
    data['logo_2'] = """
  ________    _____      _____  ___________   _________________________ _____________________
 /  _____/   /  _  \    /     \ \_   _____/  /   _____/\__    ___/  _  \\______   \__    ___/
/   \  ___  /  /_\  \  /  \ /  \ |    __)_   \_____  \   |    | /  /_\  \|       _/ |    |   
\    \_\  \/    |    \/    Y    \|        \  /        \  |    |/    |    \    |   \ |    |   
 \______  /\____|__  /\____|__  /_______  / /_______  /  |____|\____|__  /____|_  / |____|   
        \/         \/         \/        \/          \/                 \/       \/           """
    data['logo_1'] = """く__,.ヘヽ.　　　　/　,ー､ 〉
　　　　　＼ ', !-─‐-i　/　/´
　　　 　 ／｀ｰ'　　　 L/／｀ヽ､
　　 　 /　 ／,　 /|　 ,　 ,　　　 ',
　　　ｲ 　/ /-‐/　ｉ　L_ ﾊ ヽ!　 i
　　　 ﾚ ﾍ 7ｲ｀ﾄ　 ﾚ'ｧ-ﾄ､!ハ|　 |
　　　　 !,/7 '0'　　 ´0iソ| 　 |　　　
　　　　 |.从"　　_　　 ,,,, / |./ 　 |
　　　　 ﾚ'| i＞.､,,__　_,.イ / 　.i 　|
　　　　　 ﾚ'| | / k_７_/ﾚ'ヽ,　ﾊ.　|
　　　　　　 | |/i 〈|/　 i　,.ﾍ |　i　|
　　　　　　.|/ /　ｉ： 　 ﾍ!　　＼　|
　　　 　 　 kヽ>､ﾊ 　 _,.ﾍ､ 　 /､!
　　　　　　 !'〈//｀Ｔ´', ＼ ｀'7'ｰr'
　　　　　　 ﾚ'ヽL__|___i,___,ンﾚ|ノ
　　　　　 　　　ﾄ-,/　|___./
　　　　　 　　　'ｰ'　　!_,.:"""

    data['games'] = {}
    data['games'][0] = getDataGame_1()
    data['games'][1] = getDataGame_2()
    data['games'][2] = getDataGame_3()

    return data

def getVars():
    return {}

def gameStart():
    n_game = int(vars['n_game'])
    print(gvars['games'][n_game - 1]['name'] + " start")

    dict = gvars['games'][n_game - 1]['dict']

    random.shuffle(dict)
    num = len(dict)

    result = gvars['games'][n_game - 1]['template']

    for i in range(num):        
        print("Input " + dict[i]['ask'])
        r = input()
        result = result.replace("@" + dict[i]['name'] + "@", r)

    print(result)    


#================================================================     
#================================================================  

gvars = getGvars()
vars = getVars()

print(gvars['logo_1'])
print('Game version: ' + gvars['version'])

def askNumberGame():

    print('Input game number (1-3)')
    n_game = input()
    n_game = str(n_game)

    if(n_game == '1' or n_game == '2' or n_game == '3'):
        vars['n_game'] = n_game
        print('Game:' + n_game + ' loading...')
        print(gvars['logo_2'])
        gameStart()

    else:
        print('No =)')
        askNumberGame()

askNumberGame()        

