#!/usr/bin/env python3
"""Combine Shelter Volunteers strategy manuscripts and their cover notes."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name):
    return json.loads((HERE / name).read_text(encoding='utf-8'))


def main():
    cover = {
        'filename': 'Strategy_Cover_Notes',
        'title': 'Strategy Cover Notes',
        'subtitle': 'Shelter Volunteers | OSS-SLU',
        'project_brand': 'Shelter Volunteers / OSS-SLU',
        'date': 'December 3, 2026',
        'author': 'PREPARE BY MATHEW for OSS-SLU',
        'revision': 'Version 1.0',
        'pages': [read('product_cover_note.json'), read('community_cover_note.json')],
    }
    result = {'documents': [read('product_manuscript.json'), read('community_manuscript.json'), cover]}
    target = HERE / 'manuscripts.json'
    target.write_text(json.dumps(result, ensure_ascii=False, indent=4) + '\n', encoding='utf-8')
    print(f'Combined {len(result["documents"])} documents: {target}')


if __name__ == '__main__':
    main()
