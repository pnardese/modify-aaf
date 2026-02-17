import opentimelineio as otio
import argparse
import sys

def main():
    parser = argparse.ArgumentParser(description='Read AAF from Avid using OpenTimelineIO and write as OTIO JSON.')
    parser.add_argument('input_aaf', help='Path to input AAF file')
    parser.add_argument('output_json', nargs='?', default=None, help='Path to output JSON file (default: input_aaf.otio)')
    
    args = parser.parse_args()
    
    try:
        # Read the AAF timeline
        timeline = otio.adapters.read_from_file(args.input_aaf, adapter_name='AAF')
        
        output_path = args.output_json or args.input_aaf + '.otio'
        
        # Write as OTIO JSON (native format created by the library)
        otio.adapters.write_to_file(timeline, output_path, adapter_name='otio_json')
        
        print(f'Successfully read {args.input_aaf} and wrote OTIO JSON to {output_path}')
        
    except Exception as e:
        print(f'Error: {e}', file=sys.stderr)
        print('Ensure OpenTimelineIO, otio-aaf-adapter, and pyaaf2 are installed:', file=sys.stderr)
        print('pip install opentimelineio otio-aaf-adapter pyaaf2', file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
