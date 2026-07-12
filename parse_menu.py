import json
import re

def parse_menu(filepath):
    categories = []
    current_category = None
    item_id_counter = 1

    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    for line in lines:
        line = line.strip()
        if not line:
            continue
        
        # Match categories: ## or ###
        cat_match = re.match(r'^#{2,3}\s+(.+)$', line)
        if cat_match:
            cat_name = cat_match.group(1).replace('⚠️ ', '').replace('ℹ️ ', '').replace('🍳 ', '').replace('🥗 ', '').replace('🍲 ', '').replace('🍽️ ', '').replace('🍝 ', '').replace('🍜 ', '').replace('🥡 ', '').replace('🥘 ', '').replace('🍔 ', '').replace('🍢 ', '').replace('🍕 ', '').replace('🥖 ', '').replace('🐟 ', '').replace('🍱 ', '').replace('🧒 ', '').replace('👥 ', '').replace('🍰 ', '').replace('☕ ', '').strip()
            
            if "Штрафы" in cat_name or "Информация" in cat_name:
                current_category = None
                continue
                
            current_category = {'category': cat_name, 'items': []}
            categories.append(current_category)
            continue

        if current_category is None:
            continue

        # Check if line is an item
        if line.startswith('*'):
            # It could be a description like *(Text)* or a new item
            if line.startswith('*(') and line.endswith(')*'):
                if len(current_category['items']) > 0:
                    current_category['items'][-1]['description'] = line[2:-2].strip()
                continue

            # Remove leading * and spaces
            item_text = line[1:].strip()
            
            clean_text = item_text.replace('**', '')
            
            desc = ""
            if '*(' in clean_text and ')*' in clean_text:
                parts = clean_text.split('*(')
                clean_text = parts[0].strip()
                desc = parts[1].split(')*')[0].strip()
            
            split_chars = ['—', '-', '–']
            name = clean_text
            price = ""
            
            for char in split_chars:
                if char in clean_text:
                    parts = clean_text.split(char, 1)
                    name = parts[0].strip()
                    price = parts[1].strip()
                    break
            
            price_val = 0
            if price:
                nums = re.findall(r'\d+', price.replace(' ', ''))
                if nums:
                    price_val = int(nums[0])
            
            item = {
                'id': item_id_counter,
                'name': name.strip(),
                'price': price_val if price_val > 0 else price,
                'description': desc
            }
            # Avoid adding empty names
            if item['name'] and item['name'] != 'Соусы (по 250':
                current_category['items'].append(item)
                item_id_counter += 1

    return categories

if __name__ == '__main__':
    filepath = r'C:\Users\AKNIYET\Desktop\kishmish\menu.txt'
    categories = parse_menu(filepath)
    
    out_path = r'c:\Users\AKNIYET\.gemini\antigravity-ide\scratch\kish-mish-menu\data.js'
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write('const menuData = ')
        json.dump(categories, f, ensure_ascii=False, indent=4)
        f.write(';\n')
    
    print(f"Parsed {sum(len(c['items']) for c in categories)} items across {len(categories)} categories.")
