# 911 Scraper - Porsche 911 Ad Extractor

This project extracts Porsche 911 car advertisement data from saved leboncoin.fr HTML pages and generates a structured CSV file.

## Features

- Extracts car ad data from HTML files in the `pages/` folder
- Intelligent title parsing to extract engine size, power, mode, and body style
- Automatic deduplication based on title, year, and odometer
- Handles missing data gracefully
- French column names for CSV output

## Installation

1. Install Python dependencies:
```bash
pip3 install -r requirements.txt
```

## Usage

Simply run the scraper script:
```bash
python3 scraper.py
```

The script will:
- Process all HTML files in the `pages/` folder
- Extract car ad data
- Remove duplicates
- Generate [911_cars.csv](911_cars.csv) in the project root

## CSV Output Columns

The generated CSV file contains the following columns in French:

- **titre** - Ad title
- **kilométrage** - Odometer reading (km)
- **prix** - Price
- **année** - Year
- **transmission** - Transmission type (Automatique/Manuelle)
- **code_postal** - Postal code
- **moteur** - Engine size (3.4 or 3.6) - extracted from title
- **puissance** - Power (300ch or 320ch) - extracted from title
- **mode** - Carrera variant (carrera, carrera 2, carrera 4) - extracted from title
- **carrosserie** - Body style (coupe, cab) - extracted from title

## Data Extraction Details

### Direct extraction from HTML:
- Ad title, price, year, odometer, transmission, postal code

### Pattern matching from title:
If you find a ads with the same title, the same year and the same odometer it's a duplication so dont put it in the csv file

Here a example of a html ads 

<article data-test-id="ad" data-qa-id="aditem_container" class="relative h-[inherit] group/adcard" aria-label="Vds ou ech 911 type 996 carrera 2"><h3 style="position:absolute;border:0;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0, 0, 0, 0);white-space:nowrap;word-wrap:normal">Vds ou ech 911 type 996 carrera 2</h3><a class="absolute inset-0" aria-label="Voir l’annonce" href="/ad/voitures/2870128027"><span aria-hidden="true" class="absolute inset-0 opacity-0" title="Voir l’annonce: Vds ou ech 911 type 996 carrera 2">Vds ou ech 911 type 996 carrera 2</span></a><div class="flex h-[inherit] flex-col styles_linkContentPointerEvents__xs5Op"><div class=""><div data-test-id="adcard-big-picture" class="adcard_7c1e7cd4d relative flex overflow-hidden duration-200"><div data-test-id="image" class="adcard_245da7934 relative before:block"><div class="adcard_f346042c5 relative h-full"><div data-spark-component="carousel" class="gap-lg relative box-border flex flex-col rounded-md group/adcard-carousel relative size-full overflow-auto [&amp;&gt;*:first-child]:size-full focus-visible:outline-hidden after:u-outline-inset after:absolute after:inset-0 after:hidden has-[.slides:focus-visible]:after:block pointer-events-auto" id="carousel::_R_2lda1m56fl35kdlm_:" role="region" aria-roledescription="carousel" data-scope="carousel" data-part="root" data-orientation="horizontal" dir="ltr" style="--slides-per-page:1;--slide-spacing:16px;--slide-item-size:calc(100% / var(--slides-per-page) - var(--slide-spacing) * (var(--slides-per-page) - 1) / var(--slides-per-page))" aria-hidden="true" aria-label="Photos de l’annonce"><div class="relative flex items-center justify-around p-0"><div data-spark-component="carousel-slides" id="carousel::_R_2lda1m56fl35kdlm_::item-group" aria-live="polite" data-scope="carousel" data-part="item-group" data-orientation="horizontal" dir="ltr" tabindex="0" style="display:grid;gap:var(--slide-spacing);scroll-snap-type:x mandatory;grid-auto-flow:column;scrollbar-width:none;grid-auto-columns:var(--slide-item-size);overflow-x:auto" class="focus-visible:u-outline relative w-full [-ms-overflow-style:none] [scrollbar-width:none] [&amp;::-webkit-scrollbar]:hidden slides size-full"><div data-spark-component="carousel-slide" id="carousel::_R_2lda1m56fl35kdlm_::item:0" role="group" aria-roledescription="slide" data-scope="carousel" data-part="item" data-index="0" data-orientation="horizontal" dir="ltr" class="default:bg-surface relative overflow-hidden size-full cursor-pointer bg-transparent" aria-hidden="false" style="scroll-snap-align: start; scroll-snap-stop: always;"><div style="object-fit:cover" data-test-id="adcard-image" class="adcard_8b14da09b bg-neutral-container relative box-border flex h-full min-h-auto min-w-auto items-center justify-center overflow-hidden size-full object-cover"><picture><source srcset="https://img.leboncoin.fr/api/v1/lbcpb1/images/d9/38/e8/d938e8ce83119b3c64724f0e209fbd92d3520a35.jpg?rule=classified-760x460-avif" type="image/avif" media="(min-width: 480px)" data-test-id="source"><source srcset="https://img.leboncoin.fr/api/v1/lbcpb1/images/d9/38/e8/d938e8ce83119b3c64724f0e209fbd92d3520a35.jpg?rule=classified-760x460-webp" type="image/webp" media="(min-width: 480px)" data-test-id="source"><source srcset="https://img.leboncoin.fr/api/v1/lbcpb1/images/d9/38/e8/d938e8ce83119b3c64724f0e209fbd92d3520a35.jpg?rule=classified-760x460-jpg" type="image/jpeg" media="(min-width: 480px)" data-test-id="source"><source srcset="https://img.leboncoin.fr/api/v1/lbcpb1/images/d9/38/e8/d938e8ce83119b3c64724f0e209fbd92d3520a35.jpg?rule=classified-628x380-avif" type="image/avif" data-test-id="source"><source srcset="https://img.leboncoin.fr/api/v1/lbcpb1/images/d9/38/e8/d938e8ce83119b3c64724f0e209fbd92d3520a35.jpg?rule=classified-628x380-webp" type="image/webp" data-test-id="source"><source srcset="https://img.leboncoin.fr/api/v1/lbcpb1/images/d9/38/e8/d938e8ce83119b3c64724f0e209fbd92d3520a35.jpg?rule=classified-628x380-jpg" type="image/jpeg" data-test-id="source"><img loading="lazy" src="https://img.leboncoin.fr/api/v1/lbcpb1/images/d9/38/e8/d938e8ce83119b3c64724f0e209fbd92d3520a35.jpg?rule=ad-image" alt="" class="absolute inset-0 m-auto size-full object-cover"></picture></div>

<a class="absolute inset-0" aria-hidden="true" href="/ad/voitures/2870128027"></a></div><div data-spark-component="carousel-slide" id="carousel::_R_2lda1m56fl35kdlm_::item:2" role="group" aria-roledescription="slide" data-scope="carousel" data-part="item" data-index="2" data-orientation="horizontal" dir="ltr" class="default:bg-surface relative overflow-hidden size-full cursor-pointer bg-transparent" aria-hidden="true" style="scroll-snap-align: start; scroll-snap-stop: always;" inert=""><div style="object-fit:cover" data-test-id="adcard-image" class="adcard_8b14da09b bg-neutral-container relative box-border flex h-full min-h-auto min-w-auto items-center justify-center overflow-hidden size-full object-cover hidden"><picture><source srcset="https://img.leboncoin.fr/api/v1/lbcpb1/images/c0/16/36/c016369661b9fe38e44994a948c0f26b9e672f9f.jpg?rule=classified-760x460-avif" type="image/avif" media="(min-width: 480px)" data-test-id="source"><source srcset="https://img.leboncoin.fr/api/v1/lbcpb1/images/c0/16/36/c016369661b9fe38e44994a948c0f26b9e672f9f.jpg?rule=classified-760x460-webp" type="image/webp" media="(min-width: 480px)" data-test-id="source"><source srcset="https://img.leboncoin.fr/api/v1/lbcpb1/images/c0/16/36/c016369661b9fe38e44994a948c0f26b9e672f9f.jpg?rule=classified-760x460-jpg" type="image/jpeg" media="(min-width: 480px)" data-test-id="source"><source srcset="https://img.leboncoin.fr/api/v1/lbcpb1/images/c0/16/36/c016369661b9fe38e44994a948c0f26b9e672f9f.jpg?rule=classified-628x380-avif" type="image/avif" data-test-id="source"><source srcset="https://img.leboncoin.fr/api/v1/lbcpb1/images/c0/16/36/c016369661b9fe38e44994a948c0f26b9e672f9f.jpg?rule=classified-628x380-webp" type="image/webp" data-test-id="source"><source srcset="https://img.leboncoin.fr/api/v1/lbcpb1/images/c0/16/36/c016369661b9fe38e44994a948c0f26b9e672f9f.jpg?rule=classified-628x380-jpg" type="image/jpeg" data-test-id="source"><img loading="lazy" src="https://img.leboncoin.fr/api/v1/lbcpb1/images/c0/16/36/c016369661b9fe38e44994a948c0f26b9e672f9f.jpg?rule=ad-image" alt="" class="absolute inset-0 m-auto size-full object-cover"></picture></div><style>

<a class="absolute inset-0" aria-hidden="true" href="/ad/voitures/2870128027"></a></div></div><div data-spark-component="carousel-controls" class="default:px-lg pointer-events-none absolute inset-0 flex flex-row items-center justify-between px-md! size-full opacity-0 transition-opacity duration-300 ease-in-out group-has-[:focus-visible]/adcard-carousel:opacity-100 md:group-hover/adcard-carousel:opacity-100" data-scope="carousel" data-part="control" data-orientation="horizontal" data-test-id="carousel-arrows"><button data-spark-component="carousel-prev-button" type="button" class="u-shadow-border-transition box-border inline-flex items-center justify-center gap-md whitespace-nowrap default:px-lg text-body-1 font-bold focus-visible:u-outline min-w-sz-44 h-sz-44 rounded-lg cursor-pointer bg-surface text-on-surface hover:bg-surface-hovered enabled:active:bg-surface-hovered focus-visible:bg-surface-hovered pl-0 pr-0 text-body-1 pointer-events-auto cursor-pointer shadow-sm disabled:invisible" aria-busy="false" aria-live="off" id="carousel::_R_2lda1m56fl35kdlm_::prev-trigger" aria-controls="carousel::_R_2lda1m56fl35kdlm_::item-group" data-scope="carousel" data-part="prev-trigger" data-orientation="horizontal" dir="ltr" aria-label="Précédent"><svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" data-title="ArrowVerticalLeft" fill="currentColor" stroke="none" class="fill-current shrink-0 text-current u-current-font-size" data-spark-component="icon" aria-hidden="true" focusable="false"><path fill-rule="evenodd" d="m16.7,2.28c.38.38.4,1.02.03,1.41l-7.69,8.31,7.69,8.31c.37.4.36,1.03-.03,1.41-.38.38-.99.37-1.36-.03l-7.87-8.51c-.15-.16-.27-.34-.35-.54-.08-.21-.12-.43-.12-.65s.04-.44.12-.65c.08-.2.2-.38.35-.54L15.34,2.31c.37-.4.98-.41,1.36-.03Z"></path></svg></button><button data-spark-component="carousel-next-button" type="button" class="u-shadow-border-transition box-border inline-flex items-center justify-center gap-md whitespace-nowrap default:px-lg text-body-1 font-bold focus-visible:u-outline min-w-sz-44 h-sz-44 rounded-lg cursor-pointer bg-surface text-on-surface hover:bg-surface-hovered enabled:active:bg-surface-hovered focus-visible:bg-surface-hovered pl-0 pr-0 text-body-1 pointer-events-auto cursor-pointer shadow-sm disabled:invisible" aria-busy="false" aria-live="off" id="carousel::_R_2lda1m56fl35kdlm_::next-trigger" aria-controls="carousel::_R_2lda1m56fl35kdlm_::item-group" data-scope="carousel" data-part="next-trigger" data-orientation="horizontal" dir="ltr" aria-label="Suivant"><svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" data-title="ArrowVerticalRight" fill="currentColor" stroke="none" class="fill-current shrink-0 text-current u-current-font-size" data-spark-component="icon" aria-hidden="true" focusable="false"><path fill-rule="evenodd" d="m7.3,2.28c-.38.38-.4,1.02-.03,1.41l7.69,8.31-7.69,8.31c-.37.4-.36,1.03.03,1.41.38.38.99.37,1.36-.03l7.87-8.51c.15-.16.27-.34.35-.54.08-.21.12-.43.12-.65s-.04-.44-.12-.65c-.08-.2-.2-.38-.35-.54L8.66,2.31c-.37-.4-.98-.41-1.36-.03Z"></path></svg></button></div></div><div data-spark-component="carousel-page-picker" role="radiogroup" id="carousel::_R_2lda1m56fl35kdlm_::indicator-group" data-scope="carousel" data-part="indicator-group" data-orientation="horizontal" dir="ltr" class="flex-wrap items-center justify-center default:min-h-sz-16 flex bottom-sz-12 absolute inset-x-0"><button data-spark-component="carousel-page-indicator" role="radio" id="carousel::_R_2lda1m56fl35kdlm_::indicator:0" aria-checked="true" data-scope="carousel" data-part="indicator" data-orientation="horizontal" data-index="0" data-state="active" tabindex="0" aria-label="Passer à la photo 1 sur 3" class="border-outline group relative flex justify-center border-0 hover:cursor-pointer m-sm rounded-sm transition-all duration-[200ms] ease-linear w-sz-8 h-sz-8 data-[state=active]:w-sz-32 data-[state=active]:h-sz-8 data-[state=edge]:w-sz-4 data-[state=edge]:h-sz-4 data-[state=hidden]:m-0 data-[state=hidden]:size-0 data-[state=active]:bg-surface bg-surface/dim-2 size-2 rounded-full"></button><button data-spark-component="carousel-page-indicator" role="radio" id="carousel::_R_2lda1m56fl35kdlm_::indicator:1" aria-checked="false" data-scope="carousel" data-part="indicator" data-orientation="horizontal" data-index="1" data-state="idle" tabindex="-1" aria-label="Passer à la photo 2 sur 3" class="border-outline group relative flex justify-center border-0 hover:cursor-pointer m-sm rounded-sm transition-all duration-[200ms] ease-linear w-sz-8 h-sz-8 data-[state=active]:w-sz-32 data-[state=active]:h-sz-8 data-[state=edge]:w-sz-4 data-[state=edge]:h-sz-4 data-[state=hidden]:m-0 data-[state=hidden]:size-0 data-[state=active]:bg-surface bg-surface/dim-2 size-2 rounded-full"></button><button data-spark-component="carousel-page-indicator" role="radio" id="carousel::_R_2lda1m56fl35kdlm_::indicator:2" aria-checked="false" data-scope="carousel" data-part="indicator" data-orientation="horizontal" data-index="2" data-state="idle" tabindex="-1" aria-label="Passer à la photo 3 sur 3" class="border-outline group relative flex justify-center border-0 hover:cursor-pointer m-sm rounded-sm transition-all duration-[200ms] ease-linear w-sz-8 h-sz-8 data-[state=active]:w-sz-32 data-[state=active]:h-sz-8 data-[state=edge]:w-sz-4 data-[state=edge]:h-sz-4 data-[state=hidden]:m-0 data-[state=hidden]:size-0 data-[state=active]:bg-surface bg-surface/dim-2 size-2 rounded-full"></button></div></div><div class="absolute inset-0 flex flex-col"><div class="m-md gap-md flex items-start self-stretch"><div class="ml-auto"><div data-spark-component="popover-anchor"><button data-spark-component="icon-button" type="button" class="u-shadow-border-transition box-border inline-flex items-center justify-center gap-md whitespace-nowrap default:px-lg text-body-1 font-bold focus-visible:u-outline min-w-sz-32 h-sz-32 rounded-full cursor-pointer text-on-support-container bg-surface hover:bg-support-container-hovered enabled:active:bg-support-container-hovered focus-visible:bg-support-container-hovered pl-0 pr-0 text-body-1" aria-busy="false" aria-live="off" data-test-id="adcard_favorite_button" data-qa-id="listitem_save_ad" aria-label="Ajouter l’annonce aux favoris" title="Ajouter l’annonce aux favoris" aria-pressed="false"><svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" data-title="SvgHeartOutline" fill="currentColor" class="fill-current shrink-0 text-neutral w-sz-16 h-sz-16" data-spark-component="icon" aria-hidden="true" focusable="false"><path d="M16.2833 3C14.5667 3 13.0417 3.82703 12 5.10675C10.9583 3.82703 9.43333 3 7.71667 3C4.50833 3 2 5.84672 2 9.24189C2 12.0103 3.40833 13.9951 3.975 14.7525C5.84167 17.2249 8.35 18.8615 10.6417 20.3502H10.6583C10.9083 20.5243 11.15 20.681 11.3917 20.8377C11.7167 21.0466 12.1167 21.0553 12.45 20.8551C12.6583 20.7245 12.875 20.5939 13.0833 20.4634H13.1C15.4917 18.9834 18.1167 17.3642 20.05 14.7786C20.6917 13.9168 22 11.9493 22 9.24189C22 5.84672 19.4917 3.00871 16.2833 3.00871V3ZM7.71667 5.11545C9.175 5.11545 10.475 6.07306 11.0667 7.50948C11.225 7.89253 11.5917 8.14499 11.9917 8.14499C12.3917 8.14499 12.7583 7.89253 12.9167 7.50948C13.5167 6.07306 14.8167 5.11545 16.275 5.11545C18.2667 5.11545 19.975 6.9088 19.9667 9.24189C19.9667 11.2442 18.9917 12.7415 18.4417 13.4815C16.7667 15.7362 14.4583 17.1552 12.0083 18.67L11.9333 18.7135L11.725 18.583C9.39167 17.0595 7.18333 15.6144 5.55 13.4467C5.04167 12.7763 4.00833 11.2703 4.00833 9.2506C4.00833 6.9175 5.70833 5.12416 7.70833 5.12416L7.71667 5.11545Z"></path></svg><span role="status" style="position:absolute;border:0;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0, 0, 0, 0);white-space:nowrap;word-wrap:normal">Annonce retirée des favoris</span></button></div></div></div><div class="m-md gap-md mt-auto flex items-end self-stretch"></div></div></div><style>

<div class="adcard_130463226 relative w-full"><div class="flex h-full flex-col justify-between"><div class="gap-y-sm flex min-w-0 flex-col" data-test-id="big-picture-vehicles"><p data-test-id="adcard-title" style="--line-clamp:1" class="text-body-1 text-on-surface line-clamp-(--line-clamp) font-bold break-words text-ellipsis group-hover/adcard:text-main-variant transition-colors duration-300 ease-in-out">Vds ou ech 911 type 996 carrera 2</p><div class="flex"><p class="text-callout text-on-surface leading-sz-20! flex flex-wrap items-center font-bold" data-test-id="price" aria-hidden="true"><span class="text-success">29 500&nbsp;€</span><svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg" data-title="SvgGraphArrowDown" fill="currentColor" class="fill-current shrink-0 text-success u-current-font-size" data-spark-component="icon" aria-hidden="true" focusable="false"><title>Baisse de prix</title><path fill-rule="evenodd" clip-rule="evenodd" d="M2.29289 6.3006C2.68341 5.8998 3.31658 5.8998 3.7071 6.3006L8.53842 11.2591L11.5076 8.21177C11.8239 7.89353 12.2493 7.71532 12.6922 7.71532C13.1352 7.71532 13.5605 7.89357 13.8769 8.21181L13.884 8.21898L20 14.496V11.2895C20 10.7226 20.4477 10.2631 21 10.2631C21.5523 10.2631 22 10.7226 22 11.2895V16.9737C22 17.5405 21.5523 18 21 18H15.4616C14.9093 18 14.4616 17.5405 14.4616 16.9737C14.4616 16.4069 14.9093 15.9474 15.4616 15.9474H18.5858L12.6922 9.89881L9.72307 12.9461C9.40673 13.2644 8.98139 13.4426 8.53842 13.4426C8.09546 13.4426 7.67016 13.2643 7.35382 12.9461L7.34667 12.9389L2.29289 7.75204C1.90237 7.35123 1.90237 6.7014 2.29289 6.3006Z"></path></svg></p><p class="sr-only">Prix: 29 500&nbsp;€.. Baisse de prix</p></div><div class="gap-md flex flex-wrap items-center mt-sm"><div data-spark-component="tag" class="box-border default:inline-flex default:w-fit items-center justify-center gap-sm whitespace-nowrap text-caption font-bold px-md h-sz-20 rounded-full bg-support-container text-on-support-container" aria-hidden="false">Paiement sécurisé</div></div><div class="adcard_46a669571"><div class="text-body-2 text-on-surface inline-flex flex-wrap items-baseline mt-sm" data-test-id="ad-params-light" aria-hidden="true">1998<span class="mx-sm text-neutral inline-block font-bold last:hidden">·</span>164000 km<span class="mx-sm text-neutral inline-block font-bold last:hidden">·</span>Essence<span class="mx-sm text-neutral inline-block font-bold last:hidden">·</span>Automatique<span class="mx-sm text-neutral inline-block font-bold last:hidden">·</span></div><p class="sr-only">Année: "1998". Kilométrage: "164000 km". Carburant: "Essence". Boîte de vitesse: "Automatique"</p></div

<div class="adcard_84a5c3b0f"><div class="h-sz-40 flex flex-wrap overflow-hidden mt-sm" data-test-id="ad-params-labels" aria-hidden="true"><div class="text-body-2 text-on-surface relative h-full whitespace-nowrap not-first:pl-lg"><p class="text-neutral">Année</p><p>1998</p></div><div class="text-body-2 text-on-surface relative h-full whitespace-nowrap not-first:pl-lg"><p class="text-neutral">Kilométrage</p><p>164000 km</p></div><div class="text-body-2 text-on-surface relative h-full whitespace-nowrap not-first:pl-lg"><p class="text-neutral">Carburant</p><p>Essence</p></div><div class="text-body-2 text-on-surface relative h-full whitespace-nowrap not-first:pl-lg"><p class="text-neutral">Boîte de vitesse</p><p>Automatique</p></div></div><p class="sr-only">Année: "1998". Kilométrage: "164000 km". Carburant: "Essence". Boîte de vitesse: "Automatique"</p></div>

</div><div class="mt-sm gap-md flex justify-between"><p class="text-caption text-neutral" aria-hidden="true">Louhans 71500</p><p class="sr-only">Située à Louhans 71500.</p></div></div></div><style>.


In this example 
the title is Vds ou ech 911 type 996 carrera 2
the price is 29 500
the odometer is 164000
the transmission is Automatique
the year is 1998
the postal code is 71500



### Pattern matching from title (flexible, case-insensitive):
- **Engine** (moteur): 3.4, 3.6 (handles variations like "3,4", "3.4L")
- **Power** (puissance): 300ch, 320ch (handles "300 ch", "300CV")
- **Mode**: carrera, carrera 2, carrera 4 (handles "carrera2", "C2", "C4")
- **Body style** (carrosserie): coupe, cab (handles "coupé", "cabriolet")

## Example

For the ad: "Vds ou ech 911 type 996 carrera 2"
- **titre**: Vds ou ech 911 type 996 carrera 2
- **prix**: 29500
- **kilométrage**: 164000
- **transmission**: Automatique
- **année**: 1998
- **code_postal**: 71500
- **mode**: carrera 2

## Deduplication

The scraper automatically removes duplicate ads based on the combination of:
- Title (titre)
- Year (année)
- Odometer (kilométrage)

Only the first occurrence of each unique ad is kept.

