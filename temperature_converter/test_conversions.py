import temp_logic

def test_logic():
    print("Running tests...")
    
    # Test freezing point of water
    # 0°C = 32°F
    assert temp_logic.convert(0, 'C', 'F') == 32.0
    
    # Test boiling point of water
    # 100°C = 373.15K
    assert temp_logic.convert(100, 'C', 'K') == 373.15
    
    # Test Absolute Zero
    # 0K = -273.15°C
    assert temp_logic.convert(0, 'K', 'C') == -273.15
    
    # Test Rankine (Freezing point)
    # 32°F = 491.67R
    assert temp_logic.convert(32, 'F', 'R') == 491.67

    print("All tests passed!")

if __name__ == "__main__":
    test_logic()
