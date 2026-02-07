#!/usr/bin/env python3
"""
Test microphone input with specific device
"""
import speech_recognition as sr
import time

def test_microphone(mic_index=None):
    recognizer = sr.Recognizer()
    
    # List available microphones
    mic_list = sr.Microphone.list_microphone_names()
    print("Available microphones:")
    for i, name in enumerate(mic_list):
        marker = " (SELECTED)" if i == mic_index else ""
        print(f"[{i}] {name}{marker}")
    
    # Use specific microphone if provided, otherwise default
    if mic_index is not None and mic_index < len(mic_list):
        mic = sr.Microphone(device_index=mic_index)
        print(f"\nTesting with microphone: {mic_list[mic_index]}")
    else:
        mic = sr.Microphone()
        print(f"\nTesting with default microphone")
    
    try:
        with mic as source:
            print("Adjusting for ambient noise... (please wait)")
            recognizer.adjust_for_ambient_noise(source, duration=2)
            print("Ambient noise adjustment complete!")
            
            print("\nPlease speak something now (you have 5 seconds)...")
            try:
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
                print("Processing speech...")
                
                # Try Google Speech Recognition
                try:
                    text = recognizer.recognize_google(audio)
                    print(f"✓ Recognized: '{text}'")
                    return True
                except sr.UnknownValueError:
                    print("✗ Google Speech Recognition could not understand audio")
                except sr.RequestError as e:
                    print(f"✗ Google Speech Recognition error: {e}")
                    
            except sr.WaitTimeoutError:
                print("✗ Listening timed out - no speech detected")
                
    except Exception as e:
        print(f"✗ Error accessing microphone: {e}")
    
    return False

if __name__ == "__main__":
    print("=== Microphone Test ===")
    
    # Test with Realtek microphone (index 7)
    success = test_microphone(7)
    
    if not success:
        print("\nTrying with default microphone...")
        test_microphone()
    
    print("\nTest complete!")
