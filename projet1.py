import secrets
import string
def generer_mot_de_passe(longueur):
    tous_les_caracteres = string.ascii_letters + string.digits + string.punctuation
    mot_de_passe= ""

    for i in range(longueur):
        mot_de_passe += secrets.choice(tous_les_caracteres)
    return mot_de_passe

def sauvegarder_mot_de_passe(mdp):
    choix_sauvegarde= input("Voulez-vous sauvegarder ce mot de passe dans un ficher ? (oui/non) : ").strip().lower()
    if choix_sauvegarde == "oui":
        nom_site= input("Pour quel site ou service est ce mot de passe ? : ")
        with open("mes_mots_de_passe.txt", "a" , encoding="utf-8") as fichier:
                  fichier.write(f"Site : {nom_site} | Mot de passe : {mdp}\n")
        print("\n[SUCCES] Mot de passe sauvegarder dans 'mes_mots_de_passe.txt' . ")


print("\033[1m--- GENERATEUR DE MOTS DE PASSE SECURISE ---\033[0m")
demande1= input(" Souhaitez-vous créer votre mot de passe ? (oui/non) : ").strip().lower()
if demande1 == "oui" :
    mot_de_passe_valide= False 
    while not mot_de_passe_valide :
        mdp_utilisateur= input (" Entrez le mot de passe de votre choix : ")

        longueur_ok= False
        contient_chiffre= False
        contient_majiscule= False
        contient_special= False

        if len(mdp_utilisateur) >= 12 :
            longueur_ok= True
        for lettre in mdp_utilisateur :
            if lettre.isdigit :
                contient_chiffre= True
            if lettre.isupper :
                contient_majiscule= True
            if lettre in string.punctuation :
                contient_special= True
        if not longueur_ok :
            print(" CONSEIL: Votre mot de passe est trop court. Entrez au moins 12 caractères ")
        if not contient_chiffre :
            print(" CONSEIL: Ajoutez au moins un chiffre (0-9). ")
        if not contient_majiscule :
            print(" CONSEIL: Ajoutez au moins une majiscule (A-Z). ")
        if not contient_special :
            print(" CONSEIL: Ajoutez au moins un caractère spécial. ")

        if longueur_ok and contient_chiffre and contient_majiscule and contient_special :
            print(" VOTRE MOT DE PASSE EST SOLIDE ! ")
            mot_de_passe_valide= True
            sauvegarder_mot_de_passe(mdp_utilisateur)
        else:
            print("\nLe mot de passe n'est pas sécurisé veillez réessayer.\n ")

if demande1== "non" : 
    print(" Un mot de passe vous sera proposé ")
    mdp_genere= generer_mot_de_passe(12)
    print(f" VOTRE MOT DE PASSE GENERE EST: {mdp_genere}") 
    sauvegarder_mot_de_passe(mdp_genere)
print("")
print("\033[1m--- QUELQUES CONSEILS PRATIQUES ---\033[0m")

print("_Un mot de passe fort ne suffit pas : activez toujours le MFA (Double Authntification).")
print("_Le chiffrement est indispensable ne stockez jamais des données sensibles en clair.")
print("_Auditez régulièrement vos accès et supprimez les comptes ou sessions inactifs.")
print("_Méfiez-vous du social engineering : la faille humaine reste la plus exploitée.")
conseils_securite= [
    "_ Ne réutilisez jamais le même mot de passe sur plusieurs sites.",
    "_ Utiliser un gestionnaire de mots de passe pour stocker vos accès.",
    "_ Eviter d'ouvrir des sites louches ou inconnus.",
    "_Mefiez-vous du pishing: vérifiez toujours l'expéditeur des e-mails."
]
print("\n" + "_" * 40)
print("---  BONUS SECURITE ---")
print(secrets.choice(conseils_securite))
print("_" * 40)
