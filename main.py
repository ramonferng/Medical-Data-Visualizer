from medical_data_visualizer import draw_cat_plot, draw_heat_map

# Generate plots
draw_cat_plot()
draw_heat_map()

# Run tests
import unittest
from test_module import MedicalDataVisualizerTestCase

if __name__ == "__main__":
    unittest.main()
