#!/usr/bin/env python3
"""
Test script to demonstrate the improvements made to the weather scraper.
Tests various Indian cities, villages, and pincodes.
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from improved_weather import ImprovedWeatherFetcher

def test_locations():
    """
    Test various locations to demonstrate the improvements.
    """
    fetcher = ImprovedWeatherFetcher()
    
    # Test cases: (location, expected_improvement)
    test_cases = [
        ("Hassan", "Should resolve to Hassan, Karnataka, India (not Rabat, Morocco)"),
        ("570001", "Should resolve to Mysore pincode"),
        ("Chikmagalur", "Should resolve to Chikmagalur, Karnataka, India"),
        ("Sakleshpur", "Should resolve to Sakleshpur, Karnataka, India"),
        ("Bangalore", "Should resolve to Bangalore, Karnataka, India"),
        ("Mysore", "Should resolve to Mysore, Karnataka, India"),
        ("Delhi", "Should resolve to Delhi, India"),
        ("Mumbai", "Should resolve to Mumbai, Maharashtra, India"),
    ]
    
    print("Testing Weather Scraper Improvements")
    print("=" * 60)
    print()
    
    for location, description in test_cases:
        print(f"Testing: {location}")
        print(f"Expected: {description}")
        print("-" * 40)
        
        try:
            data = fetcher.fetch_weather_data(location)
            
            if "error" in data:
                print(f"❌ Error: {data['error']}")
            else:
                print(f"✅ Location: {data['location']}")
                print(f"   Current: {data['current_conditions']['temperature_c']}°C, {data['current_conditions']['weather_description']}")
                print(f"   Forecast days: {len(data['forecast'])}")
                print(f"   Data quality: {data['data_quality']}")
                
                # Show forecast summary
                if data['forecast']:
                    print("   Forecast:")
                    for i, day in enumerate(data['forecast'][:3]):
                        print(f"     Day {i+1}: {day['max_temp_c']}°C/{day['min_temp_c']}°C")
        
        except Exception as e:
            print(f"❌ Exception: {str(e)}")
        
        print()
        print("=" * 60)
        print()

def test_pincode_mapping():
    """
    Test pincode mapping functionality.
    """
    fetcher = ImprovedWeatherFetcher()
    
    # Test pincodes from different states
    pincodes = [
        ("570001", "Mysore, Karnataka"),
        ("560001", "Bangalore, Karnataka"),
        ("110001", "Delhi"),
        ("400001", "Mumbai, Maharashtra"),
        ("600001", "Chennai, Tamil Nadu"),
        ("700001", "Kolkata, West Bengal"),
    ]
    
    print("Testing Pincode Mapping")
    print("=" * 40)
    print()
    
    for pincode, expected in pincodes:
        print(f"Testing pincode: {pincode}")
        print(f"Expected: {expected}")
        
        try:
            data = fetcher.fetch_weather_data(pincode)
            if "error" not in data:
                print(f"✅ Resolved to: {data['location']}")
            else:
                print(f"❌ Error: {data['error']}")
        except Exception as e:
            print(f"❌ Exception: {str(e)}")
        
        print()

if __name__ == "__main__":
    print("Weather Scraper Improvement Tests")
    print("=" * 50)
    print()
    
    # Test location resolution
    test_locations()
    
    # Test pincode mapping
    test_pincode_mapping()
    
    print("Test completed!")
