from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class PopulationPage:
    def __init__(self,driver):
        self.driver=driver
 # Locator for the world population counter element
        self.population_count=(By.XPATH,"//div[@class='counter-ticker is-size-2-mobile']")
    def get_population_count(self):
        population=WebDriverWait(self.driver,20).until(
            EC.visibility_of_element_located(
               self.population_count 
            )   
        )
        return population.text