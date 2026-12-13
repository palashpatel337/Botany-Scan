"""
Comprehensive Agricultural Disease Knowledge Base.
Contains detailed diagnostic information, symptoms, organic remedies,
chemical treatments, and prevention guidelines for all 38 PlantVillage classes.
"""

from typing import Dict, Any

DISEASE_DATABASE: Dict[str, Dict[str, Any]] = {
    "Apple Scab": {
        "crop": "Apple",
        "condition": "Apple Scab",
        "is_healthy": False,
        "severity": "Moderate",
        "pathogen": "Venturia inaequalis (Fungus)",
        "description": "A serious fungal disease that attacks apple leaves and fruit, causing olive-green to black velvety spots that cork and deform produce.",
        "symptoms": [
            "Olive-green to dull brown velvety spots on upper leaf surfaces",
            "Yellowing and premature leaf drop",
            "Scabby, cracked lesions on apple skin causing stunted fruit"
        ],
        "organic_remedies": [
            "Apply sulfur or liquid lime-sulfur sprays early in the growing season before rain events",
            "Spray neem oil or bio-fungicides based on Bacillus subtilis",
            "Rake and destroy fallen leaves in autumn to reduce overwintering spore reserves"
        ],
        "chemical_treatments": [
            "Captan or Mancozeb protective fungicides during early bud break",
            "Myclobutanil or Difenoconazole systemic sprays for curative action"
        ],
        "prevention": [
            "Plant resistant apple varieties (e.g., Liberty, Prima, Freedom, Enterprise)",
            "Prune trees annually to maintain open canopies for rapid leaf drying",
            "Avoid overhead irrigation; use drip lines at the root zone"
        ]
    },
    "Apple with Black Rot": {
        "crop": "Apple",
        "condition": "Black Rot (Frogeye Leaf Spot)",
        "is_healthy": False,
        "severity": "High",
        "pathogen": "Botryosphaeria obtusa (Fungus)",
        "description": "Attacks leaves, trunks, and fruit. On leaves it manifests as 'frogeye' circular spots, while causing rot in maturing fruit and cankers on branches.",
        "symptoms": [
            "Frogeye spots: small purple specks expanding into brown centers with dark margins",
            "Firm, concentric dark brown rings on rotting apples",
            "Sunken cankers with rough bark on limbs and twigs"
        ],
        "organic_remedies": [
            "Prune out dead branches, twigs, and mummified fruit at least 15 cm below visible infection",
            "Spray copper-based organic fungicides at delayed dormant stage",
            "Apply compost tea to strengthen plant vigor"
        ],
        "chemical_treatments": [
            "Thiophanate-methyl combined with Captan during bloom and petal-fall",
            "Flint (Trifloxystrobin) or Pristine (pyraclostrobin + boscalid)"
        ],
        "prevention": [
            "Sanitize pruning shears between cuts using 70% isopropyl alcohol",
            "Maintain balanced tree nutrition; avoid excessive nitrogen fertilization",
            "Protect trees from winter injury and mechanical weed trimmer damage"
        ]
    },
    "Cedar Apple Rust": {
        "crop": "Apple",
        "condition": "Cedar Apple Rust",
        "is_healthy": False,
        "severity": "Moderate",
        "pathogen": "Gymnosporangium juniperi-virginianae (Fungus)",
        "description": "A heteroecious rust requiring both apple trees and Eastern red cedar (juniper) to complete its alternating two-year life cycle.",
        "symptoms": [
            "Bright orange-yellow circular spots on upper leaf surfaces",
            "Small raised tubes (aecia) protruding from the underside of leaves",
            "Distorted or prematurely dropped leaves and blemished fruit"
        ],
        "organic_remedies": [
            "Spray wettable sulfur every 7-10 days from pink bud stage until petal fall",
            "Remove nearby eastern red cedars or prune cedar galls within a 1-2 mile radius",
            "Apply Bacillus subtilis biofungicide before spring spore dispersal"
        ],
        "chemical_treatments": [
            "Myclobutanil (Immunox) applied at blossom time",
            "Mancozeb or Propiconazole sprays timed with spring rains"
        ],
        "prevention": [
            "Plant resistant apple cultivars (e.g., Redfree, William's Pride, Dayton)",
            "Scout nearby ornamental junipers and remove gelatinous orange horn galls in early spring",
            "Ensure wide row spacing to maximize air movement"
        ]
    },
    "Healthy Apple": {
        "crop": "Apple",
        "condition": "Healthy",
        "is_healthy": True,
        "severity": "None",
        "pathogen": "None (Plant is healthy)",
        "description": "Apple foliage displays vibrant green color, intact margins, and uniform texture with no pathogen lesions.",
        "symptoms": [
            "Lush, glossy green foliage without discolorations or spotting",
            "Smooth bark and healthy terminal bud expansion",
            "Firm, blemish-free fruit development"
        ],
        "organic_remedies": [
            "Continue routine organic compost top-dressing in early spring",
            "Maintain natural mulch circle around root drip line"
        ],
        "chemical_treatments": [
            "No chemical intervention needed"
        ],
        "prevention": [
            "Regular scouting every 7-10 days",
            "Balanced watering and dormant oil sprays in late winter"
        ]
    },
    "Healthy Blueberry Plant": {
        "crop": "Blueberry",
        "condition": "Healthy",
        "is_healthy": True,
        "severity": "None",
        "pathogen": "None (Plant is healthy)",
        "description": "Blueberry leaves show typical deep green or blue-green color with consistent leaf veins and no fungal leaf spots or rust.",
        "symptoms": [
            "Uniform green leaf color with healthy red/bronze autumn transition",
            "Sturdy canes with strong new growth shoots",
            "Abundant, clean berry clusters"
        ],
        "organic_remedies": [
            "Maintain pine needle or pine bark mulch to preserve soil acidity (pH 4.5 - 5.2)",
            "Apply organic fish emulsion or cottonseed meal"
        ],
        "chemical_treatments": [
            "No chemical intervention needed"
        ],
        "prevention": [
            "Maintain soil pH between 4.5 and 5.5",
            "Drip irrigation to keep moisture consistent without wetting leaves"
        ]
    },
    "Cherry with Powdery Mildew": {
        "crop": "Cherry",
        "condition": "Powdery Mildew",
        "is_healthy": False,
        "severity": "Moderate",
        "pathogen": "Podosphaera clandestina (Fungus)",
        "description": "Fungal disease characterized by a white powdery coating on leaves and young shoots, curling leaves upward and reducing fruit quality.",
        "symptoms": [
            "White to light gray powdery patches on the underside or surface of young leaves",
            "Leaf distortion, blistering, and upward rolling",
            "Stunted young terminal shoot growth"
        ],
        "organic_remedies": [
            "Spray potassium bicarbonate (e.g., Kaligreen, MilStop) at first sign of powdery patches",
            "Apply horticultural mineral oils or neem oil solution",
            "Prune infected canopy shoots to expose interior to direct sunlight"
        ],
        "chemical_treatments": [
            "Myclobutanil or Quinoxyfen sprays at petal fall and shuck fall",
            "Trifloxystrobin or Boscalid rotation to prevent fungicide resistance"
        ],
        "prevention": [
            "Avoid excessive late-season nitrogen fertilizer that stimulates susceptible tender flush",
            "Prune trees to allow maximum airflow through the interior",
            "Space trees properly to avoid dense shade"
        ]
    },
    "Healthy Cherry Plant": {
        "crop": "Cherry",
        "condition": "Healthy",
        "is_healthy": True,
        "severity": "None",
        "pathogen": "None (Plant is healthy)",
        "description": "Cherry foliage is robust, deep green, and unblemished with healthy branch spurs.",
        "symptoms": [
            "Glossy dark green leaves without holes, curling, or mildew",
            "Vigorous spur formation for flower buds",
            "Clean branch development"
        ],
        "organic_remedies": [
            "Maintain weed-free tree base with organic mulch"
        ],
        "chemical_treatments": [
            "No chemical intervention needed"
        ],
        "prevention": [
            "Scout for aphids or early fungal signs in early spring",
            "Apply copper spray during winter dormancy"
        ]
    },
    "Corn (Maize) with Cercospora and Gray Leaf Spot": {
        "crop": "Corn (Maize)",
        "condition": "Cercospora / Gray Leaf Spot",
        "is_healthy": False,
        "severity": "High",
        "pathogen": "Cercospora zeae-maydis (Fungus)",
        "description": "One of the most destructive corn foliar diseases, producing distinct rectangular lesions that run parallel to leaf veins.",
        "symptoms": [
            "Narrow, rectangular tan or gray lesions restricted by leaf veins (1-6 cm long)",
            "Lesions coalesce, killing large leaf areas and causing severe blighting",
            "Premature stalk lodging and reduced grain fill"
        ],
        "organic_remedies": [
            "Tillage to bury corn crop residue and accelerate decomposition",
            "Spray bio-fungicides containing Trichoderma or Bacillus amyloliquefaciens",
            "Apply foliar sea-kelp extracts to boost natural plant immunity"
        ],
        "chemical_treatments": [
            "Azoxystrobin + Difenoconazole (Quadris Top) applied at VT (tasseling) stage",
            "Pyraclostrobin (Headline AMP) or Picoxystrobin"
        ],
        "prevention": [
            "Rotate crops for at least 1-2 years with non-host crops like soybeans or alfalfa",
            "Plant corn hybrids with high GLS resistance ratings",
            "Avoid excessively high plant populations that restrict airflow"
        ]
    },
    "Corn (Maize) with Common Rust": {
        "crop": "Corn (Maize)",
        "condition": "Common Rust",
        "is_healthy": False,
        "severity": "Moderate",
        "pathogen": "Puccinia sorghi (Fungus)",
        "description": "Fungal rust appearing on both leaf surfaces as reddish-brown powdery pustules under cool, humid conditions.",
        "symptoms": [
            "Oval to elongate cinnamon-brown powdery pustules on both upper and lower leaf surfaces",
            "Pustules rupture the epidermis, releasing rust spores that rub off on hands",
            "Yellow halos around pustules leading to chlorosis"
        ],
        "organic_remedies": [
            "Early application of wettable sulfur or copper hydroxide",
            "Use Bacillus subtilis (Serenade) bio-fungicide",
            "Plow under or compost post-harvest residue"
        ],
        "chemical_treatments": [
            "Triazole fungicides (Propiconazole, Tebuconazole) if infection reaches threshold prior to tasseling",
            "Strobilurin / Triazole combination fungicides"
        ],
        "prevention": [
            "Plant resistant corn hybrids with Rp gene resistance",
            "Early planting to avoid peak mid-summer airborne spore influx",
            "Avoid high overhead sprinkler irrigation during cloudy periods"
        ]
    },
    "Corn (Maize) with Northern Leaf Blight": {
        "crop": "Corn (Maize)",
        "condition": "Northern Corn Leaf Blight (NCLB)",
        "is_healthy": False,
        "severity": "High",
        "pathogen": "Exserohilum turcicum (Fungus)",
        "description": "Characterized by large, cigar-shaped grayish-green to tan lesions that can destroy upper canopy leaves during kernel fill.",
        "symptoms": [
            "Elongate, cigar-shaped tan lesions 2.5 to 15 cm long with rounded ends",
            "Dark olive fungal sporulation visible inside lesions during damp weather",
            "Complete leaf firing when multiple lesions merge"
        ],
        "organic_remedies": [
            "Incorporate crop residues deeply into the soil after harvest",
            "Apply compost tea sprays enriched with beneficial microorganisms",
            "Rotate with broadleaf crops to starve the pathogen"
        ],
        "chemical_treatments": [
            "Azoxystrobin + Propiconazole (Quilt Xcel)",
            "Pyraclostrobin + Fluxapyroxad (Priaxor) applied at silk emergence"
        ],
        "prevention": [
            "Select resistant hybrids (Ht genes)",
            "Crop rotation away from corn for at least 2 consecutive seasons in severe fields",
            "Ensure balanced soil potassium levels"
        ]
    },
    "Healthy Corn (Maize) Plant": {
        "crop": "Corn (Maize)",
        "condition": "Healthy",
        "is_healthy": True,
        "severity": "None",
        "pathogen": "None (Plant is healthy)",
        "description": "Strong green leaves with clear veins, upright growth, and absence of pustules, stripes, or necrotic lesions.",
        "symptoms": [
            "Uniform dark green foliage without striping or spots",
            "Sturdy stalk thickness and healthy brace root development",
            "Even ear filling and healthy silks"
        ],
        "organic_remedies": [
            "Top-dress with nitrogen-rich organic amendments during knee-high stage"
        ],
        "chemical_treatments": [
            "No chemical intervention needed"
        ],
        "prevention": [
            "Soil testing to ensure optimal N-P-K and zinc levels",
            "Maintain weed-free field borders"
        ]
    },
    "Grape with Black Rot": {
        "crop": "Grape",
        "condition": "Black Rot",
        "is_healthy": False,
        "severity": "Critical",
        "pathogen": "Guignardia bidwellii (Fungus)",
        "description": "One of the most destructive grape diseases in warm, humid regions. Attacks leaves, shoots, and turns entire berry clusters into hard, shriveled black mummies.",
        "symptoms": [
            "Small, circular reddish-brown leaf spots with dark margins and tiny black dots (pycnidia)",
            "Soft, sunken brown spots on berries rapidly expanding to envelop entire fruit",
            "Berries shrivel into hard, wrinkled black mummies that cling to clusters"
        ],
        "organic_remedies": [
            "Prune out and destroy all mummified berries and infected canes during winter pruning",
            "Apply liquid copper or copper octanoate (soap) at bud break and early bloom",
            "Keep canopy open to maximize solar penetration and wind speed"
        ],
        "chemical_treatments": [
            "Mancozeb or Captan applied from 2-inch shoot stage through post-bloom",
            "Myclobutanil (Rally) or Tebuconazole for curative control"
        ],
        "prevention": [
            "Meticulous winter sanitation: burn or bury mummies on the ground",
            "Canopy management: shoot positioning, leaf removal around grape clusters",
            "Select less susceptible varieties if planting in humid regions"
        ]
    },
    "Grape with Esca (Black Measles)": {
        "crop": "Grape",
        "condition": "Esca (Black Measles)",
        "is_healthy": False,
        "severity": "High",
        "pathogen": "Complex of Phaeomoniella chlamydospora, Phaeoacremonium minimum, and Fomitiporia mediterranea",
        "description": "A destructive wood vascular trunk disease manifesting as 'tiger-stripe' leaf patterns and spotted, cracked fruit.",
        "symptoms": [
            "Tiger-stripe pattern: interveinal yellowing drying into necrotic red-brown stripes",
            "Small dark purple-brown spots on grape skins ('measles')",
            "Sudden wilting and vine collapse ('apoplexy') in hot mid-summer weather"
        ],
        "organic_remedies": [
            "Apply Trichoderma-based bio-protectants to fresh pruning wounds",
            "Perform remedial trunk surgery: cut infected cordons back to healthy white wood",
            "Avoid pruning during wet periods"
        ],
        "chemical_treatments": [
            "Apply wound sealants or Thiophanate-methyl wound paints immediately after pruning cuts",
            "No curative systemic chemical exists for wood infection; prevention is paramount"
        ],
        "prevention": [
            "Prune vines late in winter when healing is faster",
            "Disinfect pruning shears regularly with bleach or ethanol",
            "Use certified disease-free nursery planting stock"
        ]
    },
    "Grape with Isariopsis Leaf Spot": {
        "crop": "Grape",
        "condition": "Isariopsis Leaf Spot (Leaf Blight)",
        "is_healthy": False,
        "severity": "Moderate",
        "pathogen": "Pseudocercospora cladosporioides / Phaeoisariopsis vitis (Fungus)",
        "description": "Late-season foliar disease causing brown angular spots on older leaves, leading to defoliation and compromised vine cold hardiness.",
        "symptoms": [
            "Irregular or angular dark brown to reddish spots on older basal leaves",
            "A delicate velvety grayish mold on the lower leaf surface corresponding to the spots",
            "Premature leaf drop causing sunburn on exposed clusters"
        ],
        "organic_remedies": [
            "Spray copper hydroxide or Bordeaux mixture after harvest before leaf fall",
            "Collect and destroy fallen leaf litter beneath trellises"
        ],
        "chemical_treatments": [
            "Mancozeb or Chlorothalonil early in the season",
            "Azoxystrobin or Pyraclostrobin during summer canopy growth"
        ],
        "prevention": [
            "Improve vineyard air circulation via summer pruning and leaf thinning",
            "Maintain vine balance and avoid excessive canopy shading"
        ]
    },
    "Healthy Grape Plant": {
        "crop": "Grape",
        "condition": "Healthy",
        "is_healthy": True,
        "severity": "None",
        "pathogen": "None (Plant is healthy)",
        "description": "Grape leaves are broad, vibrant green with clean lobes and serrations, supporting thriving fruit clusters.",
        "symptoms": [
            "Even green leaf blade without tiger-striping, spots, or powdery films",
            "Clean grape stems and intact waxy bloom on berries",
            "Healthy cane lignification in autumn"
        ],
        "organic_remedies": [
            "Maintain compost cover and beneficial cover crops (clover, vetch) between rows"
        ],
        "chemical_treatments": [
            "No chemical intervention needed"
        ],
        "prevention": [
            "Routine dormant season pruning and bud monitoring",
            "Regular trellis maintenance"
        ]
    },
    "Orange with Citrus Greening": {
        "crop": "Orange",
        "condition": "Citrus Greening (Huanglongbing - HLB)",
        "is_healthy": False,
        "severity": "Critical",
        "pathogen": "Candidatus Liberibacter asiaticus (Bacteria vectored by Asian Citrus Psyllid)",
        "description": "The most catastrophic citrus disease globally. Causes asymmetric leaf mottling, yellow shoots, small bitter lopsided fruit, and tree death.",
        "symptoms": [
            "Asymmetrical blotchy mottle on leaves crossing leaf veins (unlike nutrient deficiency)",
            "Yellow shoots standing out on one branch ('yellow dragon')",
            "Small, lopsided fruit that stays green at the blossom end with bitter, sour juice"
        ],
        "organic_remedies": [
            "Release biological control agents such as Tamarixia radiata parasitoid wasps to suppress psyllids",
            "Spray horticultural petroleum oils or kaolin clay to repel psyllid feeding",
            "Strictly eradicate and destroy confirmed positive trees to safeguard nearby groves"
        ],
        "chemical_treatments": [
            "Aggressive coordinated psyllid vector management: Imidacloprid, Thiamethoxam, or Cyantraniliprole",
            "Foliar micronutrient nutritional sprays (zinc, manganese, iron) to sustain tree production"
        ],
        "prevention": [
            "Plant only certified disease-free rootstocks from insect-proof nurseries",
            "Never transport plant material from HLB quarantine zones",
            "Monitor citrus groves continuously using yellow sticky insect traps"
        ]
    },
    "Peach with Bacterial Spot": {
        "crop": "Peach",
        "condition": "Bacterial Spot",
        "is_healthy": False,
        "severity": "High",
        "pathogen": "Xanthomonas arboricola pv. pruni (Bacteria)",
        "description": "Affects peach leaves, twigs, and fruit, creating shot-hole leaf lesions and deep, gummy pits on fruit.",
        "symptoms": [
            "Water-soaked angular purple-brown spots on leaf tips and margins",
            "Leaf tissue inside spots falls out, giving a 'shot-hole' appearance",
            "Severe leaf drop causing sunscald on peaches and cracked fruit with oozing gum"
        ],
        "organic_remedies": [
            "Apply copper bactericide at dormant season and petal fall with caution to avoid phytotoxicity",
            "Spray oxytetracycline formulations where registered and certified",
            "Plant windbreaks to decrease sandblasting wound injuries during windstorms"
        ],
        "chemical_treatments": [
            "Copper hydroxide / Copper sulfate applied in late autumn and bud swell",
            "Oxytetracycline (Mycoshield) sprays during post-bloom warm humid periods"
        ],
        "prevention": [
            "Choose resistant peach varieties (e.g., Candor, Biscoe, Redhaven, Reliance)",
            "Avoid high nitrogen fertilizers that cause tender succulent vegetative flushes",
            "Prune carefully to facilitate quick leaf drying"
        ]
    },
    "Healthy Peach Plant": {
        "crop": "Peach",
        "condition": "Healthy",
        "is_healthy": True,
        "severity": "None",
        "pathogen": "None (Plant is healthy)",
        "description": "Lanceolate peach foliage is uniform green with clean leaf blades, free of shot-holes, curl, or gumming.",
        "symptoms": [
            "Smooth, lance-shaped leaves with unblemished green surface",
            "No oozing sap on branches and clean bark",
            "Flawless velvety peach skin development"
        ],
        "organic_remedies": [
            "Organic mulch around drip line and dormant lime-sulfur spray before bud break"
        ],
        "chemical_treatments": [
            "No chemical intervention needed"
        ],
        "prevention": [
            "Spring foliar inspections and summer fruit thinning"
        ]
    },
    "Bell Pepper with Bacterial Spot": {
        "crop": "Bell Pepper",
        "condition": "Bacterial Spot",
        "is_healthy": False,
        "severity": "High",
        "pathogen": "Xanthomonas euvesicatoria / X. vesicatoria (Bacteria)",
        "description": "A destructive seed-borne bacterial infection causing water-soaked spots on pepper leaves, extensive leaf dropping, and blistered fruit.",
        "symptoms": [
            "Small, circular or irregular water-soaked spots turning dark brown with yellow halos",
            "Leaves turn yellow and drop prematurely, leaving fruit prone to sunscald",
            "Rough, raised brown warts or scab-like lesions on bell pepper fruit"
        ],
        "organic_remedies": [
            "Spray copper octanoate or fixed copper combined with Bacillus amyloliquefaciens",
            "Hot water seed treatment (50°C for 25 minutes) before planting",
            "Mulch beds with plastic or straw to prevent splash dispersal from soil"
        ],
        "chemical_treatments": [
            "Copper hydroxide mixed with Mancozeb (acts synergistically against copper-tolerant strains)",
            "Acibenzolar-S-methyl (Actigard) systemic acquired resistance inducer"
        ],
        "prevention": [
            "Plant certified disease-free, resistant pepper hybrids (races 1-10 resistance)",
            "Never handle plants when wet with dew or rain",
            "Rotate crops with non-solanaceous species (corn, beans, brassicas) for 2-3 years"
        ]
    },
    "Healthy Bell Pepper Plant": {
        "crop": "Bell Pepper",
        "condition": "Healthy",
        "is_healthy": True,
        "severity": "None",
        "pathogen": "None (Plant is healthy)",
        "description": "Glossy green pepper foliage with sturdy upright branching, crisp leaves, and vigorous white blossoms.",
        "symptoms": [
            "Deep green leaves without chlorosis, spots, or puckering",
            "Strong central stem and robust branch forks",
            "Firm, glossy bell peppers without blemish"
        ],
        "organic_remedies": [
            "Balanced organic fertilizer (5-5-5) with calcium to prevent blossom end rot"
        ],
        "chemical_treatments": [
            "No chemical intervention needed"
        ],
        "prevention": [
            "Consistent soil moisture using drip irrigation",
            "Staking or caging to support heavy fruit load"
        ]
    },
    "Potato with Early Blight": {
        "crop": "Potato",
        "condition": "Early Blight",
        "is_healthy": False,
        "severity": "Moderate to High",
        "pathogen": "Alternaria solani (Fungus)",
        "description": "Common foliar disease marked by concentric brown rings ('target board') on older leaves, reducing tuber yield.",
        "symptoms": [
            "Circular brown-black spots with concentric rings resembling a target board",
            "Yellowing around lesions that progresses upward from bottom leaves",
            "Premature defoliation; sunken, dark leathery lesions on potato tubers"
        ],
        "organic_remedies": [
            "Copper fungicides applied before disease spreads to the upper canopy",
            "Bio-fungicides like Bacillus subtilis or Streptomyces lydicus",
            "Prune infected bottom leaves touching the soil surface"
        ],
        "chemical_treatments": [
            "Chlorothalonil (Bravo) or Mancozeb protective sprays",
            "Azoxystrobin or Boscalid rotation to mitigate resistance"
        ],
        "prevention": [
            "Plant certified disease-free seed tubers",
            "3-year crop rotation avoiding other Solanaceae (tomatoes, peppers, eggplants)",
            "Avoid overhead irrigation; keep foliage dry, especially late in the day"
        ]
    },
    "Potato with Late Blight": {
        "crop": "Potato",
        "condition": "Late Blight",
        "is_healthy": False,
        "severity": "Critical",
        "pathogen": "Phytophthora infestans (Oomycete)",
        "description": "The notorious cause of the Irish Potato Famine. A rapid, devastating water mold that can wipe out entire fields within a few rainy days.",
        "symptoms": [
            "Irregular, water-soaked dark brown or purplish lesions on leaves and stems",
            "White cottony fungal growth on the underside of leaves during high humidity",
            "Entire plants turn black, collapse, and emit a rotting odor; tubers turn brown with dry rot"
        ],
        "organic_remedies": [
            "Preventive copper sprays (Bordeaux mixture or copper sulfate) before humid rainy weather",
            "Immediately destroy and bury heavily infected plants to stop airborne sporangia",
            "Do not compost infected haulms"
        ],
        "chemical_treatments": [
            "Mandipropamid (Revus), Cymoxanil (Curzate), or Fluopicolide (Presidio)",
            "Mefenoxam or Chlorothalonil tank mixes applied immediately upon regional blight warning"
        ],
        "prevention": [
            "Plant certified late blight-resistant potato cultivars (e.g., Sarpo Mira, Defender, Elba)",
            "Hill soil well over tubers to prevent spores washing down into the soil",
            "Monitor regional late blight forecasting networks"
        ]
    },
    "Healthy Potato Plant": {
        "crop": "Potato",
        "condition": "Healthy",
        "is_healthy": True,
        "severity": "None",
        "pathogen": "None (Plant is healthy)",
        "description": "Lush compound green leaves with healthy stems, strong canopy cover, and excellent tuber bulking.",
        "symptoms": [
            "Compound green leaflets with no necrotic rings, water-soaking, or leaf drop",
            "Erect green stems without dark lesions",
            "Strong root and healthy stolon formation"
        ],
        "organic_remedies": [
            "Hill plants with organic straw or soil to protect tubers from light"
        ],
        "chemical_treatments": [
            "No chemical intervention needed"
        ],
        "prevention": [
            "Maintain soil moisture at 70-80% field capacity during tuber initiation"
        ]
    },
    "Healthy Raspberry Plant": {
        "crop": "Raspberry",
        "condition": "Healthy",
        "is_healthy": True,
        "severity": "None",
        "pathogen": "None (Plant is healthy)",
        "description": "Deep green serrated leaflets on upright canes with zero rust pustules, spur blight, or leaf spot.",
        "symptoms": [
            "Vibrant green trifoliate/pinnate leaves with clean silvery undersides",
            "Sturdy primocanes and floricanes free of purple cankers",
            "Plump, symmetrical berry development"
        ],
        "organic_remedies": [
            "Maintain compost mulch layer and good trellis support"
        ],
        "chemical_treatments": [
            "No chemical intervention needed"
        ],
        "prevention": [
            "Prune out spent floricanes immediately after harvesting season",
            "Maintain 60 cm row width for sunlight penetration"
        ]
    },
    "Healthy Soybean Plant": {
        "crop": "Soybean",
        "condition": "Healthy",
        "is_healthy": True,
        "severity": "None",
        "pathogen": "None (Plant is healthy)",
        "description": "Trifoliate leaves exhibit healthy deep green coloration, clear vein patterns, and abundant active nitrogen-fixing root nodules.",
        "symptoms": [
            "Uniform green trifoliate foliage without mosaic, rust pustules, or frog-eye spots",
            "Robust upright stem branching with strong pod set",
            "Healthy pink-centered nodules on root system"
        ],
        "organic_remedies": [
            "Inoculate seeds with Bradyrhizobium japonicum before planting"
        ],
        "chemical_treatments": [
            "No chemical intervention needed"
        ],
        "prevention": [
            "Crop rotation with corn or small grains",
            "Maintain optimal soil phosphorus and potassium balance"
        ]
    },
    "Squash with Powdery Mildew": {
        "crop": "Squash",
        "condition": "Powdery Mildew",
        "is_healthy": False,
        "severity": "Moderate",
        "pathogen": "Podosphaera xanthii (Fungus)",
        "description": "Ubiquitous cucurbit disease causing talcum powder-like white spots that engulf squash leaves, leading to premature leaf death and sunburned fruit.",
        "symptoms": [
            "Circular white powdery fungal spots on upper and lower leaf surfaces and petioles",
            "Leaves turn yellow, brown, and dry to a crisp parchment consistency",
            "Premature defoliation resulting in reduced yields and poor fruit sweetness"
        ],
        "organic_remedies": [
            "Spray baking soda (sodium bicarbonate) or potassium bicarbonate (1 tbsp/gal water with horticultural soap)",
            "Dilute milk spray (40% milk / 60% water) exposed to sunlight produces natural antiseptic radicals",
            "Neem oil or horticultural oil applied at early onset"
        ],
        "chemical_treatments": [
            "Myclobutanil, Quinoxyfen, or Cyflufenamid",
            "Rotate fungicide chemical classes (FRAC codes) to avoid resistance"
        ],
        "prevention": [
            "Choose resistant varieties (look for PM resistance on seed packets)",
            "Plant in full sun with wide spacing (at least 1-1.5 meters)",
            "Drip irrigate early in the morning so leaves stay dry"
        ]
    },
    "Strawberry with Leaf Scorch": {
        "crop": "Strawberry",
        "condition": "Leaf Scorch",
        "is_healthy": False,
        "severity": "Moderate",
        "pathogen": "Diplocarpon earlianum (Fungus)",
        "description": "Common foliar disease of strawberries producing numerous small, irregular dark purple blotches that cause leaves to curl and look scorched.",
        "symptoms": [
            "Numerous irregular dark purple spots (1-5 mm) lacking white centers (distinguishing it from leaf spot)",
            "Spots coalesce, turning the entire leaf purplish-brown and drying out leaf margins",
            "Leaves appear burned or scorched; fruit stalks become girdled and produce small, unpalatable berries"
        ],
        "organic_remedies": [
            "Mow and remove older foliage immediately after renovation of June-bearing beds",
            "Apply copper octanoate or copper hydroxide before bloom",
            "Spray compost tea to colonize leaf surface with competitive microbes"
        ],
        "chemical_treatments": [
            "Captan or Thiram applied from emergence through post-harvest",
            "Azoxystrobin or Pyraclostrobin during severe outbreaks"
        ],
        "prevention": [
            "Plant resistant strawberry cultivars (e.g., Allstar, Earliglow, Honeoye)",
            "Ensure excellent field drainage and avoid overhead sprinkler systems",
            "Keep strawberry beds free of weeds that impede air flow"
        ]
    },
    "Healthy Strawberry Plant": {
        "crop": "Strawberry",
        "condition": "Healthy",
        "is_healthy": True,
        "severity": "None",
        "pathogen": "None (Plant is healthy)",
        "description": "Deep green trifoliate leaves, robust crowns, clean white flowers with bright yellow centers, and vigorous runners.",
        "symptoms": [
            "Vibrant, glossy serrated green leaves without purple spots or scorched edges",
            "Firm, upright petioles and clean fruit calyxes",
            "Bright red, succulent strawberry fruit development"
        ],
        "organic_remedies": [
            "Pine needle or clean straw mulch beneath foliage to keep berries off bare soil"
        ],
        "chemical_treatments": [
            "No chemical intervention needed"
        ],
        "prevention": [
            "Replace strawberry plants every 3-4 years to avoid disease accumulation"
        ]
    },
    "Tomato with Bacterial Spot": {
        "crop": "Tomato",
        "condition": "Bacterial Spot",
        "is_healthy": False,
        "severity": "High",
        "pathogen": "Xanthomonas perforans / X. vesicatoria (Bacteria)",
        "description": "Infects leaves, stems, and fruit. Produces small, greasy water-soaked spots that become necrotic, causing extensive defoliation.",
        "symptoms": [
            "Small (less than 3 mm) dark, water-soaked circular spots with yellow halos",
            "Spots merge, causing leaves to appear ragged, turn brown, and drop",
            "Small, raised, scab-like blister spots on green fruit"
        ],
        "organic_remedies": [
            "Foliar spray of copper soap (copper octanoate) combined with Bacillus amyloliquefaciens",
            "Disinfect seeds with hot water (50°C for 25 minutes) before planting",
            "Sanitize trellising stakes and pruning shears with 10% bleach solution"
        ],
        "chemical_treatments": [
            "Copper hydroxide mixed with Mancozeb",
            "Bacteriophage treatments (OmniLytics AgriPhage) targeted to specific Xanthomonas strains"
        ],
        "prevention": [
            "Never work among tomato plants when foliage is wet",
            "Utilize drip tape irrigation rather than overhead sprinklers",
            "Rotate crops for at least two seasons away from solanaceous plants"
        ]
    },
    "Tomato with Early Blight": {
        "crop": "Tomato",
        "condition": "Early Blight",
        "is_healthy": False,
        "severity": "High",
        "pathogen": "Alternaria solani (Fungus)",
        "description": "A very common fungal disease starting on lower leaves with characteristic concentric ring target spots, leading to rapid upward defoliation.",
        "symptoms": [
            "Dark brown to black spots with distinct concentric rings (target pattern)",
            "Yellow halo surrounding lesions, with lower leaves dying first",
            "Dark, sunken, leathery cankers near the soil line on stems and stem-end fruit rot"
        ],
        "organic_remedies": [
            "Prune off the lowest 30-45 cm of tomato leaves to eliminate splash-up from soil",
            "Mulch heavily around the base with straw, leaves, or plastic",
            "Apply copper-based fungicides or Serenade (Bacillus subtilis) at first symptom"
        ],
        "chemical_treatments": [
            "Chlorothalonil (Daconil) or Mancozeb protective sprays every 7-10 days",
            "Azoxystrobin (Quadris) or Boscalid (Endura) for systemic protection"
        ],
        "prevention": [
            "Stake or cage plants to keep foliage elevated and well-aerated",
            "Practice 3-year crop rotation without tomatoes, potatoes, or eggplants",
            "Clean up and burn or dispose of all crop debris at season end"
        ]
    },
    "Tomato with Late Blight": {
        "crop": "Tomato",
        "condition": "Late Blight",
        "is_healthy": False,
        "severity": "Critical",
        "pathogen": "Phytophthora infestans (Oomycete)",
        "description": "An aggressive, fast-moving blight capable of destroying whole tomato crops in days under cool, wet conditions.",
        "symptoms": [
            "Large, irregular water-soaked pale green or dark greasy brown lesions on leaves",
            "White velvety fungal sporulation on the underside of leaves during damp mornings",
            "Dark brown, greasy, firm rot on green and ripe tomato fruit"
        ],
        "organic_remedies": [
            "Immediate proactive spraying with copper sulfate or Bordeaux mixture before rain storms",
            "Pull out, bag, and discard infected plants immediately on sunny afternoons to stop spore spread",
            "Never allow infected plant tissue to remain on the soil or compost pile"
        ],
        "chemical_treatments": [
            "Mandipropamid (Revus) or Dimethomorph (Forum)",
            "Chlorothalonil + Cymoxanil tank mix during outbreak conditions"
        ],
        "prevention": [
            "Plant resistant tomato varieties (e.g., Mountain Magic, Defiant, Iron Lady, Plum Regal)",
            "Provide ample spacing (60-90 cm) between plants in full sun",
            "Ensure morning drip irrigation only"
        ]
    },
    "Tomato with Leaf Mold": {
        "crop": "Tomato",
        "condition": "Leaf Mold",
        "is_healthy": False,
        "severity": "Moderate",
        "pathogen": "Passalora fulva (formerly Cladosporium fulvum) (Fungus)",
        "description": "Primarily plagues greenhouse and high-tunnel tomatoes in high humidity, causing pale yellow spots on top with olive-green mold underneath.",
        "symptoms": [
            "Pale yellow, indistinct blotches on the upper surface of older leaves",
            "Dense, velvety olive-green to grayish-brown mold on the leaf underside directly below the yellow spots",
            "Leaves curl, wither, and drop prematurely"
        ],
        "organic_remedies": [
            "Significantly increase greenhouse ventilation and reduce humidity below 85%",
            "Spray copper fungicides or bio-fungicides (Trichoderma harzianum)",
            "Carefully strip infected lower leaves into plastic bags to minimize spore spread"
        ],
        "chemical_treatments": [
            "Chlorothalonil or Mancozeb protective sprays",
            "Difenoconazole or Cyprodinil for curative intervention"
        ],
        "prevention": [
            "Choose greenhouse tomato varieties with Cf resistance genes (Cf-2, Cf-4, Cf-9)",
            "Space plants widely and prune suckers to optimize airflow",
            "Warm high tunnels in the evening to reduce dew condensation"
        ]
    },
    "Tomato with Septoria Leaf Spot": {
        "crop": "Tomato",
        "condition": "Septoria Leaf Spot",
        "is_healthy": False,
        "severity": "High",
        "pathogen": "Septoria lycopersici (Fungus)",
        "description": "Very common and destructive foliar disease causing hundreds of tiny circular spots with gray centers and black specks on lower foliage.",
        "symptoms": [
            "Numerous small (2-3 mm) circular spots with dark brown margins and light gray/tan centers",
            "Tiny black pimple-like dots (pycnidia) clearly visible inside the center of each spot",
            "Leaves yellow and drop rapidly from the bottom of the plant upward"
        ],
        "organic_remedies": [
            "Remove and destroy infected bottom leaves as soon as first spots appear",
            "Apply copper fungicides (copper octanoate) every 7 days during rainy spells",
            "Cover soil with cardboard and straw mulch to create a physical barrier"
        ],
        "chemical_treatments": [
            "Chlorothalonil (Daconil) applied preventively",
            "Azoxystrobin or Pyraclostrobin rotated every 10-14 days"
        ],
        "prevention": [
            "Water only at ground level with soaker hoses or drip irrigation",
            "Control solanaceous weeds (e.g., horse nettle, nightshade) near the garden",
            "Perform deep autumn cleanup and rotate crops"
        ]
    },
    "Tomato with Spider Mites or Two-spotted Spider Mite": {
        "crop": "Tomato",
        "condition": "Two-Spotted Spider Mite Infestation",
        "is_healthy": False,
        "severity": "Moderate to High",
        "pathogen": "Tetranychus urticae (Arachnid Pest)",
        "description": "Tiny pests that suck chlorophyll from leaf cells during hot, dry weather, leaving yellow speckles and fine webbing.",
        "symptoms": [
            "Fine yellow or white stippling (tiny dots) on upper leaf surfaces",
            "Delicate silken webbing beneath leaves and around growing tips",
            "Leaves turn bronze or yellow, dry up, and fall off in heavy infestations"
        ],
        "organic_remedies": [
            "Spray with insecticidal soap or horticultural neem oil, ensuring thorough coverage of leaf undersides",
            "Release predatory mites such as Phytoseiulus persimilis or Neoseiulus californicus",
            "Blast undersides of leaves with strong streams of cold water to disrupt webs"
        ],
        "chemical_treatments": [
            "Bifenazate (Acramite) or Spiromesifen (Oberon)",
            "Abamectin (Agri-Mek) miticide"
        ],
        "prevention": [
            "Avoid excessive synthetic nitrogen which boosts mite reproduction",
            "Keep paths and garden areas moist to settle dust (spider mites thrive in dusty conditions)",
            "Isolate and inspect new transplants before introducing into gardens"
        ]
    },
    "Tomato with Target Spot": {
        "crop": "Tomato",
        "condition": "Target Spot",
        "is_healthy": False,
        "severity": "High",
        "pathogen": "Corynespora cassiicola (Fungus)",
        "description": "Attacks leaves and fruit in warm, humid climates, causing brown necrotic lesions with concentric rings and severe defoliation.",
        "symptoms": [
            "Pinpoint brown spots expanding into circular lesions with subtle concentric rings and light brown centers",
            "Lesions can crack open, giving leaves a torn, ragged look",
            "Circular sunken lesions on green or ripe tomatoes with dark centers"
        ],
        "organic_remedies": [
            "Spray copper fungicides combined with bio-fungicides like Bacillus subtilis",
            "Improve plant spacing to accelerate canopy drying",
            "Remove infected foliage and fruit promptly"
        ],
        "chemical_treatments": [
            "Fluopyram + Trifloxystrobin (Luna Sensation)",
            "Chlorothalonil or Azoxystrobin applications"
        ],
        "prevention": [
            "Avoid overhead irrigation; use drip irrigation exclusively",
            "Stake and prune tomato suckers for open canopy architecture",
            "Destroy all solanaceous crop residues after harvest"
        ]
    },
    "Tomato Yellow Leaf Curl Virus": {
        "crop": "Tomato",
        "condition": "Tomato Yellow Leaf Curl Virus (TYLCV)",
        "is_healthy": False,
        "severity": "Critical",
        "pathogen": "Begomovirus (Vectored by Sweetpotato Whitefly - Bemisia tabaci)",
        "description": "One of the most destructive tomato viruses worldwide. Stunts plant growth, curls leaves upward, and prevents fruit set.",
        "symptoms": [
            "Severe upward curling and cupping of leaflets ('spoon-like')",
            "Prominent yellowing (chlorosis) of leaf margins and interveinal areas",
            "Extreme plant stunting with bushy, upright growth; blossoms drop without setting fruit"
        ],
        "organic_remedies": [
            "Spray insecticidal soap or horticultural mineral oil to manage whitefly vectors",
            "Hang yellow sticky cards throughout the garden to trap adult whiteflies",
            "Immediately pull and bag virus-infected plants to prevent whiteflies spreading it"
        ],
        "chemical_treatments": [
            "No chemical cure exists for viral infections; manage vector whiteflies",
            "Systemic neonicotinoids (Dinotefuran, Imidacloprid) or Cyantraniliprole to suppress whiteflies"
        ],
        "prevention": [
            "Plant TYLCV-resistant hybrids (look for 'TYLCV' resistance label, e.g., Tycoon, Red Bounty)",
            "Cover young seedlings with fine insect-exclusion row covers (0.6 mm mesh)",
            "Maintain a weed-free buffer to eliminate wild host reservoirs"
        ]
    },
    "Tomato Mosaic Virus": {
        "crop": "Tomato",
        "condition": "Tomato Mosaic Virus (ToMV)",
        "is_healthy": False,
        "severity": "High",
        "pathogen": "Tobamovirus (Mechanically transmitted virus)",
        "description": "An extraordinarily stable virus transmitted mechanically by touch, contaminated tools, or seeds, causing mottled leaves and unripened fruit.",
        "symptoms": [
            "Mottling with alternating light green and dark green patches on leaves",
            "Distortion or fern-like thinning ('shoestringing') of leaf blades",
            "Internal brown browning in fruit walls and uneven fruit ripening"
        ],
        "organic_remedies": [
            "Immediately dig up and dispose of infected plants (do not compost)",
            "Wash hands and tools in whole milk or trisodium phosphate (TSP) which denatures viral proteins",
            "Ban smoking and tobacco use near plants (tobacco can harbor related mosaic viruses)"
        ],
        "chemical_treatments": [
            "No chemical treatments or viricides exist for plant viruses",
            "Sanitize pruning tools in 20% nonfat dry milk solution or 10% bleach"
        ],
        "prevention": [
            "Plant resistant tomato varieties labeled with 'ToMV' or 'TMV' resistance (e.g., Celebrity, Big Beef)",
            "Purchase certified virus-free seed stock",
            "Practice strict garden hygiene and sanitize all stakes and cages between seasons"
        ]
    },
    "Healthy Tomato Plant": {
        "crop": "Tomato",
        "condition": "Healthy",
        "is_healthy": True,
        "severity": "None",
        "pathogen": "None (Plant is healthy)",
        "description": "Vibrant, deep green foliage with sturdy glandular stems, clean leaflets, and healthy blossoms with high fruit set.",
        "symptoms": [
            "Uniform green leaf color with no mottling, yellowing, or necrotic spots",
            "Robust central stem and sturdy flower clusters with healthy yellow petals",
            "Smooth, firm, glossy tomato fruit developing normally"
        ],
        "organic_remedies": [
            "Top-dress with well-rotted organic compost and worm castings",
            "Apply Epsom salts (magnesium sulfate) or calcium foliar spray as needed"
        ],
        "chemical_treatments": [
            "No chemical intervention needed"
        ],
        "prevention": [
            "Stake and prune plants regularly for superior sun exposure and ventilation",
            "Mulch baseline to keep soil moisture uniform and prevent splashback",
            "Perform weekly scouting of leaf undersides"
        ]
    }
}


FASTAI_TO_LABEL = {
    "Apple___Apple_scab": "Apple Scab",
    "Apple___Black_rot": "Apple with Black Rot",
    "Apple___Cedar_apple_rust": "Cedar Apple Rust",
    "Apple___healthy": "Healthy Apple",
    "Blueberry___healthy": "Healthy Blueberry Plant",
    "Cherry_(including_sour)___Powdery_mildew": "Cherry with Powdery Mildew",
    "Cherry_(including_sour)___healthy": "Healthy Cherry Plant",
    "Corn_(maize)___Cercospora_leaf_spot Gray_leaf_spot": "Corn (Maize) with Cercospora and Gray Leaf Spot",
    "Corn_(maize)___Common_rust_": "Corn (Maize) with Common Rust",
    "Corn_(maize)___Northern_Leaf_Blight": "Corn (Maize) with Northern Leaf Blight",
    "Corn_(maize)___healthy": "Healthy Corn (Maize) Plant",
    "Grape___Black_rot": "Grape with Black Rot",
    "Grape___Esca_(Black_Measles)": "Grape with Esca (Black Measles)",
    "Grape___Leaf_blight_(Isariopsis_Leaf_Spot)": "Grape with Isariopsis Leaf Spot",
    "Grape___healthy": "Healthy Grape Plant",
    "Orange___Haunglongbing_(Citrus_greening)": "Orange with Citrus Greening",
    "Peach___Bacterial_spot": "Peach with Bacterial Spot",
    "Peach___healthy": "Healthy Peach Plant",
    "Pepper,_bell___Bacterial_spot": "Bell Pepper with Bacterial Spot",
    "Pepper,_bell___healthy": "Healthy Bell Pepper Plant",
    "Potato___Early_blight": "Potato with Early Blight",
    "Potato___Late_blight": "Potato with Late Blight",
    "Potato___healthy": "Healthy Potato Plant",
    "Raspberry___healthy": "Healthy Raspberry Plant",
    "Soybean___healthy": "Healthy Soybean Plant",
    "Squash___Powdery_mildew": "Squash with Powdery Mildew",
    "Strawberry___Leaf_scorch": "Strawberry with Leaf Scorch",
    "Strawberry___healthy": "Healthy Strawberry Plant",
    "Tomato___Bacterial_spot": "Tomato with Bacterial Spot",
    "Tomato___Early_blight": "Tomato with Early Blight",
    "Tomato___Late_blight": "Tomato with Late Blight",
    "Tomato___Leaf_Mold": "Tomato with Leaf Mold",
    "Tomato___Septoria_leaf_spot": "Tomato with Septoria Leaf Spot",
    "Tomato___Spider_mites Two-spotted_spider_mite": "Tomato with Spider Mites or Two-spotted Spider Mite",
    "Tomato___Target_Spot": "Tomato with Target Spot",
    "Tomato___Tomato_Yellow_Leaf_Curl_Virus": "Tomato Yellow Leaf Curl Virus",
    "Tomato___Tomato_mosaic_virus": "Tomato Mosaic Virus",
    "Tomato___healthy": "Healthy Tomato Plant"
}

def get_disease_info(label: str) -> Dict[str, Any]:
    """Retrieve disease info by label, or provide a smart fallback."""
    if label in FASTAI_TO_LABEL:
        label = FASTAI_TO_LABEL[label]

    if label in DISEASE_DATABASE:
        return DISEASE_DATABASE[label]

    # Attempt case-insensitive or partial matching
    normalized = label.strip().lower()
    for db_label, info in DISEASE_DATABASE.items():
        if db_label.lower() == normalized:
            return info

    is_healthy = "healthy" in normalized
    return {
        "crop": "Plant",
        "condition": label,
        "is_healthy": is_healthy,
        "severity": "None" if is_healthy else "Moderate",
        "pathogen": "Unknown",
        "description": f"Diagnosis for {label}.",
        "symptoms": ["Visible irregularities on foliage"] if not is_healthy else ["Uniform green leaf surface"],
        "organic_remedies": ["Inspect regularly and maintain balanced soil nutrition"],
        "chemical_treatments": ["Consult local agricultural extension service for targeted remedies"] if not is_healthy else ["None required"],
        "prevention": ["Crop rotation and proper air circulation"]
    }
