# DOCX Parser - Herramienta de Localización

Parser básico de documentos Word (.docx) que extrae texto y genera archivos JSON para traducción.

## 📋 Requerimientos

- Python 3.x
- Librerías:
  - `zipfile` (incluida en Python)
  - `json` (incluida en Python)
  - `xml.etree.ElementTree` (incluida en Python)

## 📁 Estructura del Proyecto

```
├── Python/Parser/DOCX/
│   ├── docx_parser.py      # Script principal
│   └── requirements.txt    # Dependencias
├── sample/
│   └── sample.docx         # Archivo de ejemplo
├── index.html              # Interface web
└── README.md               # Este archivo
```

## 🚀 Cómo Usar

### Paso 1: Ejecutar el Parser
```bash
cd Python/Parser/DOCX
python3 docx_parser.py
```

### Paso 2: Verificar el Resultado
El script genera un archivo `extracted_content.json` con el texto extraído.

### Paso 3: Usar la Interface Web
1. Abrir `index.html` en el navegador
2. Hacer clic en "Load JSON"
3. Seleccionar el archivo `extracted_content.json`
4. Editar las traducciones en la columna "Target"
5. Hacer clic en "Download JSON" para exportar

## 🔧 Funcionalidad

- **Extrae** párrafos de documentos Word (.docx)
- **Genera** JSON con estructura estándar para localización
- **Permite** edición de traducciones via web
- **Exporta** JSON actualizado con traducciones

## 📄 Formato JSON Generado

```json
[
    {
        "id": "seg-0001",
        "key": "paragraph-1",
        "source": "Texto original",
        "target": ""
    }
]
```