import os

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'entry.txt')
    
    excuse = "I had to negotiate the safe return of my sourdough starter from a raccoon holding it hostage in the microwave."
    
    if len(excuse) > 120:
        raise SystemExit("Error: excuse exceeds 120 characters.")
    
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(excuse)
        
    print(excuse)

if __name__ == '__main__':
    main()
