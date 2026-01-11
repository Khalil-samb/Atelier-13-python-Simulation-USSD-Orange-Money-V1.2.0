import re


solde = 10000
code_secret = 1234
nbre = 0
annuler_transfert = ""
dernier_transfert=""

# la fonction USSD, 
# l'utilisateur doit obligatoirement tapper #144# sinon entrez le code USSD s'afficgera en boucle 
def ussd():
    while True:
        code_ussd = input("Entrez le code USSD: ").strip()
        if code_ussd == "#144#":
            affichage_menu_principale()
            break
        else:
            print("code incorrect: Veuiller réessayer à nouveau ")
#fin de la fonction USSD

def option_navigation():
        print("\n-------------------------")
        print("9. Accueil")
        print("0. Precedent")

def retour_menu(choix, parent):
    if choix == "9":
        affichage_menu_principale()
    elif choix == "0":
        return parent()

        

#la fonction affichage menu: cette fonction s'affichera que si l'utilisateur  à mis le bon code ussd (#144#) et affichera les prints du debut de la fonction
def affichage_menu_principale():
    while True:
        print("=======Menu principale=========")
        print("1. Consulter votre solde")
        print("2. Acheter du credit")
        print("3. effectuer un transfert")
        print("4. Quitter")

        choix = input("\n Veuillez entrer le numéro de votre choix: ") 
        if choix == "1": 
            consultation_solde()
        elif choix == "2": 
            achat_credit_illimix()
        elif choix == "3": 
            transaction()
        elif choix == "4":
            print("Au-revoir !!")
            exit()
        else: 
            print("choix invalide: Veuiller réessayer à nouveau  ")
    #fin de la fonction affichage_menu_principale()

def message_du_solde():
    global solde
    print("opération réussit avec succés")
    print(f"votre solde est de {solde}")

#la fonction consultation_solde qui s'affiche que lorsque l'utilisateur aura l'option 1 au niveau de la fonction affiche_menu_principale        
def consultation_solde(): 
    global solde
    while True:
        print("1.solde compte orange money")
        print("2. Mon salaire")
        option_navigation()

        choix = input("\n Veuillez entrer le numéro de votre choix: ")
        if choix =="1":
            le_code_secret()

        elif choix == "2":
            print("\n votre salaire: 0.00 FCFA")
        elif choix == "9": 
            affichage_menu_principale()
        elif choix == "0":
            return
        else: 
            print("choix invalide: Veuiller réessayer à nouveau  ")
    #fin de la fonction 

def le_code_secret():
    global solde
    global code_secret
    global nbre
    print("1. confirmation")
    print("2. Annulé")

    choix = input ("entrer votre choix: ")
    if choix == "1":
        while nbre < 3:
            code = int(input("Entrez votre code secret: "))
            if code == code_secret:
                message_du_solde()
                affichage_menu_principale()
            else: 
                print("\n code incorret: veuiller réessayer à nouveau")
        nbre+=1

    elif choix == "2":
        print("\n merci d'avoir utiliser orange money")
        affichage_menu_principale()

#la fonction achat_credit_illimix utilise le meme procéder que la fonction précédent et utilise les memes regles  
def achat_credit_illimix():
    while True:
        print("\n je souhaite acheter du crédit téléphonique ou des pass internet ou un illimix")
        print("1. Pour mon numéro")
        print("2. Pour un autre numéro Orange ou kirene ")
        print("3. Pour un numéro promobile ")
        option_navigation()

        choix = input("\n Veuillez entrer le numéro de votre choix: ")
        if choix =="1":
            detail_achat_pour_moi()
        elif choix == "2":
            detail_achat_pour_autre()
        elif choix == "3":
            detail_numero_promobile()

        elif choix == "9":
            affichage_menu_principale()
        elif choix == "0":
            return 
        else:
            print("choix invalide: Veuiller réessayer à nouveau  ")
    #fin de la fonction 


#la fonction detail_achat_pour_moi qui s'execturera que si l'utilisateur a choisit 1 au niveau de la fonction achat_credit_illimix
def detail_achat_pour_moi():
    while True:
        print("j'achéte pour mon numéro")
        print("1. du crédit téléphonique")
        print("2. illimix")
        print("3. un passe wifi")
        print("4.pass internet ")
        print("6. pass exclusifs")
        print("7. pass international")
        print("8 sama numéro")
        option_navigation()

        choix = input("\n Veuillez entrer le numéro de votre choix: ")
        if choix == "9":
            affichage_menu_principale()
        elif choix == "1":
            recharger_credit()
        elif choix =="4":
            forfaits()
        elif choix == "0":
            return 
        else:
            print("choix invalide: Veuiller réessayer à nouveau  ")
    #fin de la fonction 


#la fonction detail_achat_pour_autre qui utilise le mm principe que detail achat pour moi 
def detail_achat_pour_autre():
    while True:
        print("j'achéte pour un autre numéro")
        print("1. du crédit téléphonique")
        print("2. illimix")
        print("3. un passe wifi")
        print("4.pass internet ")
        print("6. pass exclusifs")
        print("7. pass international")
        print("8 sama numéro")
        option_navigation()

        choix = input("\n Veuillez entrer le numéro de votre choix: ")
        if choix == "9":
            affichage_menu_principale()
        elif choix == "1":
            recharger_credit()
        elif choix =="4":
            forfaits()
        elif choix == "0":
            return
        else:
            print("choix invalide: Veuiller réessayer à nouveau  ")
    #fin de la fonction

#la fonction detail_numero_promobile mm fonctionnement 
def detail_numero_promobile():
    while True:
        print("je choisis l'achat souhaité")
        print("1. crédit téléphonique")
        print("2. ProMini")
        print("3. ProNet")
        print("4. ProMix")
        option_navigation()

        choix = input("\n Veuillez entrer le numéro de votre choix: ")
        if choix == "9":
            affichage_menu_principale()
        elif choix == "1":
            recharger_credit()
        elif choix == "0":
            return
        else:
            print("choix invalide: Veuiller réessayer à nouveau  ")
    #fin de la fonction 


#la fonction transaction, elle saffiche quand l'utilisateur tappera 3 au niveau de la fonction principale  
def transaction():
    while True:
        print("transférer vers: ")
        print("1. Transfert National")
        print("2. Transfert international")
        print("3. Reception internationale")
        print("4. utiliser mon code de transfert RIA")
        print("5. annuler le dernier transfert")
        option_navigation()

        choix = input("\n Veuillez entrer le numéro de votre choix: ")
        if choix == "9":
            affichage_menu_principale()
        elif choix =="1":
            transfere_argent()
        elif choix =="5":
            annuler_le_transfert()
        elif choix == "0":
            affichage_menu_principale()
        else:
            print("choix invalide: Veuiller réessayer à nouveau  ")
    #fin de la fonction 

#partie2:
def recharger_credit():
    global solde
    
    while True:
        credits_acheter = int(input("Entrez le montant que vous voulez acheter: "))
        if (solde > credits_acheter) and (solde - credits_acheter)>=0 :
            solde = solde - credits_acheter
            le_code_secret()
            print(f"\n vous avez acheter {credits_acheter}FCFA \n Votre nouveau solde est:{solde}FCFA")
            break
        else:
            print("Compte insufisant: penser à recharger votre compte ")
            exit()

def transfere_argent():
    global solde
    global annuler_transfert
    global dernier_transfert
    while True:
        numero_transfert = input("Entrez le numéro du bénéficiaire: ")
        if re.fullmatch(r"\d{9}",numero_transfert) and numero_transfert.replace(" ","").isnumeric() :
            print(f"Vous voulez envoyer au {numero_transfert}")
            break
        else:
            print("le numéro doit contenir obligatoirement 9 chiffre: réessayer à nouveau")

    while True:
        le_montant = int(input (f"vous souhaiter envoyer au {numero_transfert}, la somme de : "))
        if (solde - le_montant)>=0 :
            solde = solde - le_montant
            dernier_transfert = le_montant
            le_code_secret()
            print(f"Opération réussit: votre nouvelle solde est: {solde}")
            break
        else:
            print("compte insufisant: penser à recharger votre compte")
            exit()

def forfaits():
    global solde
    print("1. Pass 100 Mo – 500 F")
    print("2. Pass 500 Mo – 1 000 F")
    print("3. Pass 1 Go – 2 000 F")

    choix = input("Entrer votre choix: ")
    if choix == "1":
        print("vous avez acheter le forfait de 500f vous avez 100 Mo: ")
        solde = (solde - 500)
        le_code_secret()

    elif choix == "2":
        print ("vous avez acheter le forfait de 1000f vous avez 500 Mo:")
        solde = (solde - 1000)
        le_code_secret()

    elif choix == "3":
        print ("vous avez acheter le forfait de 2000f vous avez 1 Go:")
        solde = (solde - 2000)
        le_code_secret()
    else:
        print("choix incorret: veuiller réessayer à nouveau ")
        return



def annuler_le_transfert():
    global annuler_transfert
    global dernier_transfert
    global code_secret
    global solde    

    print("1. confirmer")
    print("2. annuler")

    choix = input("\n Veuillez entrer le numéro de votre choix: ")

    if choix == "1":
        code_annulation= int(input("Entrez votre code secret: "))
        if code_annulation == code_secret:
            solde = solde + dernier_transfert
            print(f"Annulation effectuer avec succés votre solde est {solde} ")
        else:
            print("Code secret incorrect veuiller réessayer")
            return
    elif choix == "2":
        print("Bravo!! Donner c'est Donner")
        return
    else:
        print("Vous avez annuler la confirmation !!")
        return
            
 
ussd()