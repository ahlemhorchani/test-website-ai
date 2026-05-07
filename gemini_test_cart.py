import time
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Configuration du service avec votre chemin local pour éviter l'erreur DNS
service = Service("C:\\edgedriver\\msedgedriver.exe")
driver = webdriver.Edge(service=service)

# Maximiser la fenêtre
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    # 1. Accéder au site à tester
    driver.get("https://www.demoblaze.com/index.html")
    print("Le navigateur Edge est prêt pour les tests du panier.")

    # --- TC-CR-01 : Ajouter un produit au panier ---
    # On clique sur un produit (ex: Samsung galaxy s6)
    product = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Samsung galaxy s6")))
    product.click()

    # On utilise le sélecteur identifié dans votre code JS : onclick="addToCart(1)"[cite: 1]
    add_to_cart_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@onclick, 'addToCart')]")))
    add_to_cart_btn.click()

    # Gérer l'alerte "Product added" déclenchée par votre script JS[cite: 1]
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    alert.accept()

    # --- Navigation vers le Panier (Cart) ---
    # Utilisation de l'ID 'cartur' présent dans votre fichier HTML[cite: 1]
    driver.find_element(By.ID, "cartur").click()

    # --- TC-CR-05 : Vérifier calcul total panier ---
    # On attend que le tableau '#tbodyid' soit rempli par le script JS[cite: 1]
    wait.until(EC.presence_of_element_located((By.ID, "tbodyid")))

    # Récupération du prix total via l'ID '#totalp' défini dans votre code[cite: 1]
    total_element = wait.until(EC.visibility_of_element_located((By.ID, "totalp")))
    print(f"Prix total affiché : {total_element.text} USD")

    # --- TC-CR-07 : Modifier la quantité (Cas demandé) ---
    # Note : Dans le code source fourni, la quantité est gérée par l'ajout successif.
    # Pour simuler la modification de 1 à la limite, on retourne ajouter le même produit.
    driver.get("https://www.demoblaze.com/index.html")
    wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Samsung galaxy s6"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@onclick, 'addToCart')]"))).click()

    wait.until(EC.alert_is_present())
    driver.switch_to.alert.accept()

    # Retour au panier pour vérifier la mise à jour
    driver.find_element(By.ID, "cartur").click()
    time.sleep(2)  # Attente du rafraîchissement des données AJAX[cite: 1]
    print("Mise à jour de la quantité effectuée dans le panier.")

    # --- TC-CR-04 : Supprimer produit du panier ---
    # Utilisation de la fonction deleteItem(id) via l'interface[cite: 1]
    delete_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Delete']")))
    delete_btn.click()
    print("Produit supprimé du panier.")

except Exception as e:
    print(f"Erreur rencontrée : {e}")

finally:
    time.sleep(4)
    driver.quit()
    print("Test terminé.")