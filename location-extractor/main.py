"""
Main entry point for the Location Extraction application.
Provides a simple CLI interface for extracting locations from text.
"""

import argparse
import sys
from location_extractor import LocationExtractor


def main():
    """
    Main function to run the location extraction CLI.
    """
    parser = argparse.ArgumentParser(
        description="Extract locations from natural language text using SpaCy NER"
    )
    
    parser.add_argument(
        "text",
        nargs="?",
        help="Text to extract locations from"
    )
    
    parser.add_argument(
        "-m", "--model",
        default="en_core_web_sm",
        help="SpaCy model to use (default: en_core_web_sm)"
    )
    
    parser.add_argument(
        "-d", "--detailed",
        action="store_true",
        help="Show detailed information about extracted locations"
    )
    
    parser.add_argument(
        "-i", "--interactive",
        action="store_true",
        help="Run in interactive mode"
    )
    
    args = parser.parse_args()
    
    # Initialize the extractor
    try:
        extractor = LocationExtractor(model_name=args.model)
    except OSError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    
    # Interactive mode
    if args.interactive:
        print("Location Extractor - Interactive Mode")
        print("Enter text to extract locations (type 'quit' or 'exit' to stop)\n")
        
        while True:
            try:
                user_input = input("Enter text: ").strip()
                
                if user_input.lower() in ["quit", "exit", "q"]:
                    print("Goodbye!")
                    break
                
                if not user_input:
                    continue
                
                locations = extractor.extract_locations(user_input)
                
                if locations:
                    print(f"Locations found: {', '.join(locations)}\n")
                else:
                    print("No locations found.\n")
                    
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
                
    # Single text input mode
    elif args.text:
        if args.detailed:
            locations = extractor.extract_locations_with_details(args.text)
            if locations:
                print("Locations found:")
                for loc in locations:
                    print(f"  - {loc['text']} (Type: {loc['label']}, "
                          f"Position: {loc['start']}-{loc['end']})")
            else:
                print("No locations found.")
        else:
            locations = extractor.extract_locations(args.text)
            if locations:
                print(f"Locations: {', '.join(locations)}")
            else:
                print("No locations found.")
    
    # No arguments provided
    else:
        parser.print_help()
        print("\nExample usage:")
        print('  python main.py "List properties in Mumbai and Delhi"')
        print('  python main.py --interactive')


if __name__ == "__main__":
    main()