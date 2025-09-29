import json
import os
import zipfile
import xml.etree.ElementTree as ET
from typing import List, Dict

def extract_docx_content(docx_path):
    paragraphs = []
    
    try:
        with zipfile.ZipFile(docx_path, 'r') as docx_zip:
            document_xml = docx_zip.read('word/document.xml')
            root = ET.fromstring(document_xml)
            
            namespaces = {
                'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
            }
            
            for paragraph in root.findall('.//w:p', namespaces):
                text_parts = []
                for text_element in paragraph.findall('.//w:t', namespaces):
                    if text_element.text:
                        text_parts.append(text_element.text)
                
                paragraph_text = ''.join(text_parts).strip()
                if paragraph_text:
                    paragraphs.append(paragraph_text)
                    
    except Exception as e:
        print(f"Error processing DOCX file: {e}")
        return []
    
    return paragraphs

def create_json_structure(paragraphs):
    json_data = []
    
    for i, paragraph in enumerate(paragraphs, 1):
        segment = {
            "id": f"seg-{i:04d}",
            "key": f"paragraph-{i}",
            "source": paragraph,
            "target": ""
        }
        json_data.append(segment)
    
    return json_data

def save_json_file(data, output_path):
    try:
        with open(output_path, 'w', encoding='utf-8') as json_file:
            json.dump(data, json_file, indent=4, ensure_ascii=False)
        print(f"JSON file saved successfully: {output_path}")
    except Exception as e:
        print(f"Error saving JSON file: {e}")

def main():
    if os.path.exists("../../../sample/sample.docx"):
        docx_file_path = "../../../sample/sample.docx"
    elif os.path.exists("sample/sample.docx"):
        docx_file_path = "sample/sample.docx"
    else:
        docx_file_path = "../../../sample/sample.docx"
    
    if not os.path.exists(docx_file_path):
        print(f"Error: DOCX file not found at {docx_file_path}")
        return
    
    print(f"Processing DOCX file: {docx_file_path}")
    
    paragraphs = extract_docx_content(docx_file_path)
    
    if not paragraphs:
        print("No text content found in the DOCX file")
        return
    
    print(f"Extracted {len(paragraphs)} paragraphs")
    
    json_data = create_json_structure(paragraphs)
    
    output_file = "extracted_content.json"
    save_json_file(json_data, output_file)
    
    print(f"Process completed. Check {output_file} for results")

if __name__ == "__main__":
    main()