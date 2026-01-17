import base64
import argparse
from pathlib import Path

class Base64EncoderDecoder:
    def __init__(self):
        self.version = "1.0"
        
    def encode_text(self, text):
        """Encode teks string ke Base64"""
        try:

            text_bytes = text.encode('utf-8')

            base64_bytes = base64.b64encode(text_bytes)

            base64_string = base64_bytes.decode('utf-8')
            return base64_string
        except Exception as e:
            print(f"Error encoding text: {e}")
            return None
    
    def decode_text(self, base64_string):
        """Decode Base64 string ke teks asli"""
        try:

            base64_bytes = base64_string.encode('utf-8')

            text_bytes = base64.b64decode(base64_bytes)

            text = text_bytes.decode('utf-8')
            return text
        except Exception as e:
            print(f"Error decoding text: {e}")
            return None
    
    def encode_file(self, input_file, output_file=None):
        """Encode file ke Base64"""
        try:

            with open(input_file, 'rb') as file:
                file_data = file.read()
            

            encoded_data = base64.b64encode(file_data)
            

            if output_file is None:
                output_file = input_file + ".b64"
            

            with open(output_file, 'wb') as file:
                file.write(encoded_data)
            
            print(f"File encoded successfully: {output_file}")
            return True
        except Exception as e:
            print(f"Error encoding file: {e}")
            return False
    
    def decode_file(self, input_file, output_file=None):
        """Decode file dari Base64"""
        try:

            with open(input_file, 'rb') as file:
                encoded_data = file.read()
            

            decoded_data = base64.b64decode(encoded_data)
            

            if output_file is None:
                if input_file.endswith('.b64'):
                    output_file = input_file[:-4]
                else:
                    output_file = input_file + ".decoded"
            

            with open(output_file, 'wb') as file:
                file.write(decoded_data)
            
            print(f"File decoded successfully: {output_file}")
            return True
        except Exception as e:
            print(f"Error decoding file: {e}")
            return False
    
    def encode_multiple_times(self, text, iterations=3):
        """Encode berulang kali"""
        result = text
        for i in range(iterations):
            result = self.encode_text(result)
        return result
    
    def decode_multiple_times(self, encoded_text, iterations=3):
        """Decode berulang kali"""
        result = encoded_text
        for i in range(iterations):
            result = self.decode_text(result)
        return result
    
    def is_base64(self, text):
        """Cek apakah string valid Base64"""
        try:
            
            base64.b64decode(text)
            return True
        except:
            return False

def interactive_mode():
    """Mode interaktif untuk pengguna"""
    encoder = Base64EncoderDecoder()
    
    while True:
        print("\n" + "="*50)
        print("BASE64 ENCODER/DECODER - INTERACTIVE MODE")
        print("="*50)
        print("1. Encode text to Base64")
        print("2. Decode Base64 to text")
        print("3. Encode file to Base64")
        print("4. Decode Base64 file")
        print("5. Multiple encoding")
        print("6. Check if string is Base64")
        print("7. Contoh penggunaan")
        print("8. Exit")
        
        choice = input("\nPilih menu (1-8): ").strip()
        
        if choice == '1':
            text = input("Masukkan teks untuk diencode: ")
            result = encoder.encode_text(text)
            if result:
                print(f"\nHasil Base64: {result}")
        
        elif choice == '2':
            base64_str = input("Masukkan Base64 string: ")
            result = encoder.decode_text(base64_str)
            if result:
                print(f"\nTeks asli: {result}")
        
        elif choice == '3':
            file_path = input("Masukkan path file: ")
            output = input("Output file (kosong untuk auto): ")
            if not output:
                output = None
            encoder.encode_file(file_path, output)
        
        elif choice == '4':
            file_path = input("Masukkan path file Base64: ")
            output = input("Output file (kosong untuk auto): ")
            if not output:
                output = None
            encoder.decode_file(file_path, output)
        
        elif choice == '5':
            text = input("Masukkan teks: ")
            iterations = int(input("Jumlah iterasi (default 3): ") or "3")
            encoded = encoder.encode_multiple_times(text, iterations)
            print(f"\nHasil setelah {iterations} kali encoding:")
            print(f"Base64: {encoded}")
            

            decoded = encoder.decode_multiple_times(encoded, iterations)
            print(f"Hasil decode kembali: {decoded}")
        
        elif choice == '6':
            text = input("Masukkan string: ")
            if encoder.is_base64(text):
                print("✓ String adalah Base64 yang valid")
            else:
                print("✗ String bukan Base64 yang valid")
        
        elif choice == '7':
            print("\n" + "-"*30)
            print("CONTOH PENGGUNAAN:")
            print("-"*30)
            

            test_text = "Hello, World!"
            print(f"\n1. Encode sederhana:")
            print(f"   Teks: '{test_text}'")
            encoded = encoder.encode_text(test_text)
            print(f"   Base64: '{encoded}'")
            decoded = encoder.decode_text(encoded)
            print(f"   Decode kembali: '{decoded}'")
            

            print(f"\n2. Contoh dari pertanyaan Anda:")
            print(f"   'hai' → Base64: '{encoder.encode_text('hai')}'")
        
        elif choice == '8':
            print("Terima kasih! Program selesai.")
            break
        
        else:
            print("Pilihan tidak valid!")

def command_line_mode():
    """Mode command line dengan argparse"""
    parser = argparse.ArgumentParser(description='Base64 Encoder/Decoder')
    parser.add_argument('action', choices=['encode', 'decode', 'check'],
                       help='Action to perform')
    parser.add_argument('input', help='Input text or file path')
    parser.add_argument('-o', '--output', help='Output file path')
    parser.add_argument('-f', '--file', action='store_true',
                       help='Process as file')
    parser.add_argument('-i', '--iterations', type=int, default=1,
                       help='Number of iterations')
    
    args = parser.parse_args()
    encoder = Base64EncoderDecoder()
    
    if args.action == 'encode':
        if args.file:
            encoder.encode_file(args.input, args.output)
        else:
            result = args.input
            for i in range(args.iterations):
                result = encoder.encode_text(result)
            print(result)
    
    elif args.action == 'decode':
        if args.file:
            encoder.decode_file(args.input, args.output)
        else:
            result = args.input
            for i in range(args.iterations):
                result = encoder.decode_text(result)
            print(result)
    
    elif args.action == 'check':
        if encoder.is_base64(args.input):
            print(f"'{args.input}' adalah Base64 yang valid")
        else:
            print(f"'{args.input}' bukan Base64 yang valid")

def simple_example():
    """Contoh penggunaan sederhana"""
    print("="*50)
    print("CONTOH PENGGUNAAN BASE64 SEDERHANA")
    print("="*50)
    
    encoder = Base64EncoderDecoder()


    text = "Python Base64 Encoding"
    print(f"\n1. Encode teks:")
    print(f"   Teks: '{text}'")
    
    encoded = encoder.encode_text(text)
    print(f"   Base64: '{encoded}'")
    
    decoded = encoder.decode_text(encoded)
    print(f"   Decode kembali: '{decoded}'")
    

    print(f"\n2. Encode berulang (3x):")
    print(f"   Teks: 'secret'")
    
    multi_encoded = encoder.encode_multiple_times('secret', 3)
    print(f"   Hasil: '{multi_encoded}'")
    

    print(f"\n3. Validasi Base64:")
    test_strings = ["aGFp", "Hello", "SGVsbG8gd29ybGQ="]
    for s in test_strings:
        is_valid = encoder.is_base64(s)
        status = "✓ Valid" if is_valid else "✗ Tidak valid"
        print(f"   '{s}': {status}")

if __name__ == "__main__":
    print("BASE64 ENCODER/DECODER PROGRAM")
    print("="*50)
    

    print("\nPilih mode:")
    print("1. Interactive Mode (Menu interaktif)")
    print("2. Command Line Mode (python script.py encode 'text')")
    print("3. Simple Example (Contoh penggunaan)")
    
    mode = input("\nPilih mode (1-3): ").strip()
    
    if mode == '1':
        interactive_mode()
    elif mode == '2':
        command_line_mode()
    elif mode == '3':
        simple_example()
    else:
        print("Menjalankan contoh sederhana...")
        simple_example()