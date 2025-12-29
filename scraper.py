#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
911 Scraper - Extract Porsche 911 car ads from saved leboncoin.fr HTML pages
"""

import os
import re
from pathlib import Path
from bs4 import BeautifulSoup
import pandas as pd


def find_html_files(folder='pages'):
    """
    Find all HTML files in the specified folder.

    Args:
        folder: Path to the folder containing HTML files

    Returns:
        List of Path objects for HTML files
    """
    pages_dir = Path(folder)
    if not pages_dir.exists():
        print(f"❌ Error: Folder '{folder}' not found!")
        return []

    # Find both .html and .htm files
    html_files = list(pages_dir.glob('*.html')) + list(pages_dir.glob('*.htm'))
    print(f"📁 Found {len(html_files)} HTML files in '{folder}/' folder")
    return html_files


def extract_from_title(title):
    """
    Extract engine, power, mode, and shape from ad title using flexible regex patterns.

    Args:
        title: Ad title string

    Returns:
        Dictionary with moteur, puissance, mode, carrosserie
    """
    title_lower = title.lower()

    # Extract engine size (3.4 or 3.6)
    moteur = ""
    engine_pattern = r'3[,.]4\s*l?'
    if re.search(engine_pattern, title_lower):
        moteur = "3.4"
    else:
        engine_pattern = r'3[,.]6\s*l?'
        if re.search(engine_pattern, title_lower):
            moteur = "3.6"

    # Extract power (300ch or 320ch)
    puissance = ""
    if re.search(r'300\s*(ch|cv)', title_lower):
        puissance = "300ch"
    elif re.search(r'320\s*(ch|cv)', title_lower):
        puissance = "320ch"

    # Extract mode (carrera 4, carrera 2, or carrera)
    mode = ""
    if re.search(r'carrera\s*4|c4\b', title_lower):
        mode = "carrera 4"
    elif re.search(r'carrera\s*2|c2\b', title_lower):
        mode = "carrera 2"
    elif re.search(r'carrera', title_lower):
        mode = "carrera"

    # Extract shape (coupe, cab, cabriolet)
    carrosserie = ""
    if re.search(r'coup[eé]', title_lower):
        carrosserie = "coupe"
    elif re.search(r'cab(?:riolet)?', title_lower):
        carrosserie = "cab"

    return {
        'moteur': moteur,
        'puissance': puissance,
        'mode': mode,
        'carrosserie': carrosserie
    }


def parse_ad_element(article):
    """
    Extract data from a single article element.

    Args:
        article: BeautifulSoup article element

    Returns:
        Dictionary with ad data
    """
    ad_data = {
        'titre': '',
        'kilométrage': '',
        'prix': '',
        'année': '',
        'transmission': '',
        'code_postal': '',
        'lien': ''
    }

    try:
        # Extract title
        title_elem = article.find('p', {'data-test-id': 'adcard-title'})
        if title_elem:
            ad_data['titre'] = title_elem.get_text(strip=True)

        # Extract link
        link_elem = article.find('a', href=True)
        if link_elem:
            href = link_elem['href']
            # Make absolute URL if relative
            if href.startswith('/'):
                ad_data['lien'] = f"https://www.leboncoin.fr{href}"
            else:
                ad_data['lien'] = href

        # Extract price - improved to handle all price formats
        price_elem = article.find('p', {'data-test-id': 'price'})
        if price_elem:
            # Try to find span with 'text-success' class first (price drops)
            price_span = price_elem.find('span', class_='text-success')

            # If not found, try any span containing € symbol
            if not price_span:
                all_spans = price_elem.find_all('span')
                for span in all_spans:
                    if '€' in span.get_text():
                        price_span = span
                        break

            # If still not found, try the whole element text
            if not price_span:
                price_text = price_elem.get_text(strip=True)
                if '€' in price_text:
                    # Extract price from full text
                    price_clean = re.sub(r'[^\d]', '', price_text.split('€')[0])
                    if price_clean:
                        ad_data['prix'] = price_clean
            else:
                # Extract from span
                price_text = price_span.get_text(strip=True)
                # Remove spaces, € symbol, and convert to number
                price_clean = re.sub(r'[^\d]', '', price_text)
                ad_data['prix'] = price_clean

        # Extract year, odometer, transmission from the detailed params
        # Try both the inline version and the labels version

        # Method 1: Try the labeled version first (more reliable)
        params_labels = article.find('div', {'data-test-id': 'ad-params-labels'})
        if params_labels:
            param_divs = params_labels.find_all('div', class_='text-body-2')
            for div in param_divs:
                paragraphs = div.find_all('p')
                if len(paragraphs) >= 2:
                    label = paragraphs[0].get_text(strip=True).lower()
                    value = paragraphs[1].get_text(strip=True)

                    if 'année' in label:
                        ad_data['année'] = value
                    elif 'kilométrage' in label or 'kilomé' in label:
                        # Extract just the number part
                        km_clean = re.sub(r'[^\d]', '', value)
                        ad_data['kilométrage'] = km_clean
                    elif 'boîte' in label or 'vitesse' in label:
                        ad_data['transmission'] = value

        # Method 2: Try the inline light version as fallback
        if not ad_data['année'] or not ad_data['kilométrage']:
            params_light = article.find('div', {'data-test-id': 'ad-params-light'})
            if params_light:
                text = params_light.get_text()
                # Try to extract year (4 digits)
                if not ad_data['année']:
                    year_match = re.search(r'\b(19\d{2}|20\d{2})\b', text)
                    if year_match:
                        ad_data['année'] = year_match.group(1)

                # Try to extract odometer (number followed by km)
                if not ad_data['kilométrage']:
                    km_match = re.search(r'(\d+)\s*km', text)
                    if km_match:
                        ad_data['kilométrage'] = km_match.group(1)

                # Try to extract transmission
                if not ad_data['transmission']:
                    if 'automatique' in text.lower():
                        ad_data['transmission'] = 'Automatique'
                    elif 'manuelle' in text.lower():
                        ad_data['transmission'] = 'Manuelle'

        # Extract postal code from location
        location_elem = article.find('p', class_='text-caption')
        if location_elem:
            location_text = location_elem.get_text(strip=True)
            # Extract 5-digit postal code
            postal_match = re.search(r'\b(\d{5})\b', location_text)
            if postal_match:
                ad_data['code_postal'] = postal_match.group(1)

    except Exception as e:
        print(f"  ⚠️  Warning: Error parsing ad element: {e}")

    return ad_data


def parse_html_file(filepath):
    """
    Parse a single HTML file and extract all ads.

    Args:
        filepath: Path to HTML file

    Returns:
        List of ad dictionaries
    """
    print(f"  📄 Processing: {filepath.name}")

    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            html_content = f.read()

        soup = BeautifulSoup(html_content, 'lxml')

        # Find all article elements with data-test-id="ad"
        articles = soup.find_all('article', {'data-test-id': 'ad'})
        print(f"     Found {len(articles)} ads")

        ads = []
        for article in articles:
            # Parse basic ad data
            ad_data = parse_ad_element(article)

            # Extract additional info from title
            if ad_data['titre']:
                title_data = extract_from_title(ad_data['titre'])
                ad_data.update(title_data)
            else:
                # Add empty fields if title is missing
                ad_data.update({
                    'moteur': '',
                    'puissance': '',
                    'mode': '',
                    'carrosserie': ''
                })

            ads.append(ad_data)

        return ads

    except Exception as e:
        print(f"  ❌ Error processing {filepath.name}: {e}")
        return []


def main():
    """
    Main function to orchestrate the scraping process.
    """
    print("=" * 60)
    print("🚗 911 Scraper - Porsche 911 Ad Extractor")
    print("=" * 60)
    print()

    # Find all HTML files
    html_files = find_html_files()
    if not html_files:
        return

    print()
    print("🔍 Parsing HTML files...")
    print()

    # Process each HTML file
    all_ads = []
    for html_file in html_files:
        ads = parse_html_file(html_file)
        all_ads.extend(ads)

    print()
    print(f"✅ Total ads extracted: {len(all_ads)}")

    if not all_ads:
        print("❌ No ads found!")
        return

    # Convert to DataFrame
    df = pd.DataFrame(all_ads)

    # Reorder columns
    columns_order = [
        'titre', 'kilométrage', 'prix', 'année', 'transmission',
        'code_postal', 'moteur', 'puissance', 'mode', 'carrosserie', 'lien'
    ]
    df = df[columns_order]

    # Remove duplicates based on title, year, and odometer
    print()
    print("🔄 Removing duplicates...")
    initial_count = len(df)
    df = df.drop_duplicates(subset=['titre', 'année', 'kilométrage'], keep='first')
    final_count = len(df)
    duplicates_removed = initial_count - final_count
    print(f"   Duplicates removed: {duplicates_removed}")
    print(f"   Final count: {final_count}")

    # Check for ads with missing data
    print()
    print("📊 Data quality check...")
    missing_price = df['prix'].eq('').sum()
    missing_year = df['année'].eq('').sum()
    missing_km = df['kilométrage'].eq('').sum()
    missing_transmission = df['transmission'].eq('').sum()
    missing_postal = df['code_postal'].eq('').sum()

    if any([missing_price, missing_year, missing_km, missing_transmission, missing_postal]):
        print("   Ads with missing data:")
        if missing_price:
            print(f"     - Missing price: {missing_price}")
        if missing_year:
            print(f"     - Missing year: {missing_year}")
        if missing_km:
            print(f"     - Missing odometer: {missing_km}")
        if missing_transmission:
            print(f"     - Missing transmission: {missing_transmission}")
        if missing_postal:
            print(f"     - Missing postal code: {missing_postal}")
    else:
        print("   ✅ All ads have complete core data!")

    # Save to CSV
    output_file = '911_cars.csv'
    print()
    print(f"💾 Saving to {output_file}...")
    df.to_csv(output_file, index=False, encoding='utf-8-sig', sep=';')  # utf-8-sig for Excel compatibility

    print()
    print("=" * 60)
    print(f"✨ Success! Data saved to {output_file}")
    print("=" * 60)
    print()
    print("📋 Summary:")
    print(f"   - HTML files processed: {len(html_files)}")
    print(f"   - Total ads found: {initial_count}")
    print(f"   - Duplicates removed: {duplicates_removed}")
    print(f"   - Final ads in CSV: {final_count}")
    print()


if __name__ == '__main__':
    main()
