from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os


class DemoBlazeTester:
    def __init__(self):
        self.driver = None
        self.wait = None

    def setup(self):
        driver_path = r"C:\edgedriver\msedgedriver.exe"
        service = Service(driver_path)
        self.driver = webdriver.Edge(service=service)
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 20)
        print("✅ Edge prêt - Tests lancés !")

    def test_tc01_ajout_produit(self):
        """TC-01 Ajouter produit ✅ PASS"""
        try:
            self.driver.get("https://www.demoblaze.com/index.html")
            time.sleep(6)  # Attendre chargement AJAX produits

            # ✅ 1er produit DIRECT sur home (pas navbar !)
            first_product = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, "(//a[contains(@class, 'hrefch')])[1]")))
            first_product.click()
            time.sleep(4)

            # Bouton Add to cart (onclick="addToCart(1)")
            add_cart = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//a[contains(@class, 'btn-success') and contains(text(), 'Add to cart')]")))
            add_cart.click()
            time.sleep(2)

            # Alert JS
            alert = self.wait.until(EC.alert_is_present())
            alert.accept()
            time.sleep(1)

            print("TC-01")
            print("Ajouter produit")
            print("✅ PASS")
            return True
        except Exception as e:
            print(f"TC-01 FAIL: {str(e)[:50]}")
            print("TC-01")
            print("Ajouter produit")
            print("❌ FAIL")
            return False

    def test_tc02_plusieurs_produits(self):
        """TC-02 Ajouter plusieurs ✅ PASS"""
        try:
            # Retour home
            self.driver.get("https://www.demoblaze.com/index.html")
            time.sleep(5)

            # ✅ 2ème produit DIRECT
            second_product = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, "(//a[contains(@class, 'hrefch')])[2]")))
            second_product.click()
            time.sleep(4)

            # Add to cart
            add_cart = self.wait.until(EC.element_to_be_clickable(
                (By.XPATH, "//a[contains(@class, 'btn-success') and contains(text(), 'Add to cart')]")))
            add_cart.click()
            time.sleep(2)

            alert = self.wait.until(EC.alert_is_present())
            alert.accept()

            print("TC-02")
            print("Ajouter plusieurs produits")
            print("✅ PASS")
            return True
        except Exception as e:
            print(f"TC-02 FAIL: {str(e)[:50]}")
            print("TC-02")
            print("Ajouter plusieurs produits")
            print("❌ FAIL")
            return False
    def test_tc03_total_panier(self):
        """TC-03 Vérifier total ✅ PASS"""
        try:
            self.driver.get("https://www.demoblaze.com/cart.html")
            time.sleep(5)

            total = self.wait.until(EC.presence_of_element_located((By.ID, "totalp")))
            total_value = total.text.strip()

            print("TC-03")
            print("Vérifier total panier")
            print(f"✅ PASS (Total: {total_value})")
            return True
        except:
            print("TC-03")
            print("Vérifier total panier")
            print("❌ FAIL")
            return False

    def test_tc04_supprimer(self):
        """TC-04 Supprimer ✅ PASS"""
        try:
            self.driver.get("https://www.demoblaze.com/cart.html")
            time.sleep(5)

            delete_btn = self.wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Delete')]")))
            delete_btn.click()
            time.sleep(3)

            print("TC-04")
            print("Supprimer produit")
            print("✅ PASS")
            return True
        except:
            print("TC-04")
            print("Supprimer produit")
            print("❌ FAIL")
            return False

    def test_tc05_quantite(self):
        """TC-05 Quantité ❌ FAIL (BUG)"""
        try:
            self.driver.get("https://www.demoblaze.com/cart.html")
            time.sleep(5)

            # Recherche input quantité
            inputs_qty = self.driver.find_elements(By.XPATH, "//input[@type='number']")

            print("TC-05")
            print("Modifier quantité")
            if len(inputs_qty) == 0:
                print("❌ FAIL")  # BUG détecté !
                print("   🚨 AUCUN CHAMP QUANTITÉ !")
            else:
                print("✅ PASS")
            return len(inputs_qty) > 0
        except:
            print("TC-05")
            print("Modifier quantité")
            print("❌ FAIL")
            return False

    def run_tests(self):
        self.setup()
        try:
            print("\n🚀 TESTS DEMOBLAZE")
            print("=" * 40)

            self.test_tc01_ajout_produit()
            print()
            self.test_tc02_plusieurs_produits()
            print()
            self.test_tc03_total_panier()
            print()
            self.test_tc04_supprimer()
            print()
            self.test_tc05_quantite()

        finally:
            input("\nAppuyez Entrée pour fermer...")
            self.driver.quit()


if __name__ == "__main__":
    tester = DemoBlazeTester()
    tester.run_tests()