import time
# Import PopulationPage class
from Task_16.pages.population_page import PopulationPage

def test_world_population(setup_launch_browser):
    # Get driver instance from fixture
    driver=setup_launch_browser
     # Create object of PopulationPage
    world_population=PopulationPage(driver)

    try:
           # Infinite loop to continuously fetch population count
        while True:
            current_population=world_population.get_population_count()
            print(f"Population count:{current_population}")
            time.sleep(1)
           # Stop execution when Ctrl + C is pressed 
    except KeyboardInterrupt:
        print("\nStopped by user")


