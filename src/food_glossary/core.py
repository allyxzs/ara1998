"""Trilingual food glossary core (stdlib only)."""

# category, en, pt, es, definition_en, definition_pt, definition_es
TERMS = [
    ('technique', 'simmer', 'cozinhar em fogo baixo', 'cocer a fuego lento', 'Cook gently just below boiling, with lazy bubbles.', 'Cozinhar suavemente logo abaixo da fervura, com bolhas preguiçosas.', 'Cocer suavemente justo antes del hervor, con burbujas perezosas.'),
    ('technique', 'blanch', 'branquear', 'blanquear', 'Brief boil, then ice bath, to set color and texture.', 'Fervura rápida e banho de gelo para fixar cor e textura.', 'Hervido breve y baño de hielo para fijar color y textura.'),
    ('technique', 'sear', 'selar', 'sellar', 'Brown the surface fast over high heat for flavor.', 'Dourar a superfície rapidamente em fogo alto para dar sabor.', 'Dorar la superficie rápido a fuego alto para dar sabor.'),
    ('technique', 'fold', 'incorporar delicadamente', 'incorporar con suavidad', 'Mix with gentle lifting strokes to keep the air in.', 'Misturar com movimentos suaves de baixo para cima para manter o ar.', 'Mezclar con movimientos suaves de abajo arriba para mantener el aire.'),
    ('technique', 'proof', 'fermentar (massa)', 'leudar', 'Let yeasted dough rise before baking.', 'Deixar a massa com fermento crescer antes de assar.', 'Dejar que la masa con levadura suba antes de hornear.'),
    ('technique', 'temper', 'temperar (chocolate)', 'atemperar', 'Heat and cool chocolate to set it glossy and snappy.', 'Aquecer e resfriar o chocolate para firmar brilhante e crocante.', 'Calentar y enfriar el chocolate para que cuaje brillante y crujiente.'),
    ('technique', 'deglaze', 'deglaçar', 'desglasar', 'Add liquid to a hot pan to lift the browned bits into a sauce.', 'Adicionar líquido à frigideira quente para soltar o fundo dourado e virar molho.', 'Añadir líquido a la sartén caliente para levantar el fondo dorado y hacer salsa.'),
    ('technique', 'julienne', 'cortar em juliana', 'cortar en juliana', 'Cut into thin matchstick strips.', 'Cortar em tiras finas como palitos de fósforo.', 'Cortar en tiras finas como cerillas.'),
    ('ingredient', 'zest', 'raspas de cítrico', 'ralladura de cítrico', 'The colored outer peel of citrus, full of aromatic oils.', 'A casca colorida externa dos cítricos, cheia de óleos aromáticos.', 'La piel coloreada exterior de los cítricos, llena de aceites aromáticos.'),
    ('ingredient', 'stock', 'caldo', 'caldo', 'Flavored liquid from simmering bones, meat or vegetables.', 'Líquido saboroso do cozimento lento de ossos, carne ou legumes.', 'Líquido sabroso de cocer huesos, carne o verduras a fuego lento.'),
    ('ingredient', 'marinade', 'marinada', 'marinada', 'Seasoned liquid food soaks in before cooking.', 'Líquido temperado em que o alimento descansa antes de cozinhar.', 'Líquido sazonado en el que el alimento reposa antes de cocinar.'),
    ('ingredient', 'brine', 'salmoura', 'salmuera', 'Salted water that seasons and moistens meat or vegetables.', 'Água salgada que tempera e umedece carnes ou legumes.', 'Agua salada que sazona y humedece carnes o verduras.'),
    ('ingredient', 'garnish', 'guarnição decorativa', 'guarnición decorativa', 'Edible decoration that finishes a dish.', 'Decoração comestível que finaliza o prato.', 'Decoración comestible que termina el plato.'),
    ('ingredient', 'umami', 'umami', 'umami', 'The savory fifth taste, found in aged cheese, mushrooms and soy.', 'O quinto gosto, salgado-saboroso, de queijos curados, cogumelos e shoyu.', 'El quinto sabor, sabroso, de quesos curados, setas y soja.'),
    ('dish', 'ceviche', 'ceviche', 'ceviche', 'Raw fish cured in citrus juice with onion and chili.', 'Peixe cru curado em suco cítrico com cebola e pimenta.', 'Pescado crudo curado en jugo cítrico con cebolla y chile.'),
    ('dish', 'risotto', 'risoto', 'risotto', 'Italian rice stirred with hot stock until creamy.', 'Arroz italiano mexido com caldo quente até ficar cremoso.', 'Arroz italiano removido con caldo caliente hasta quedar cremoso.'),
    ('dish', 'feijoada', 'feijoada', 'feijoada', 'Brazilian black-bean stew with salted and smoked meats.', 'Ensopado brasileiro de feijão preto com carnes salgadas e defumadas.', 'Guiso brasileño de frijoles negros con carnes saladas y ahumadas.'),
    ('dish', 'paella', 'paella', 'paella', 'Valencian saffron rice cooked in a wide shallow pan.', 'Arroz valenciano com açafrão cozido em panela larga e rasa.', 'Arroz valenciano con azafrán cocido en sartén ancha y baja.'),
    ('dish', 'moqueca', 'moqueca', 'moqueca', 'Brazilian fish stew with coconut milk, peppers and dendê oil.', 'Ensopado brasileiro de peixe com leite de coco, pimentões e azeite de dendê.', 'Guiso brasileño de pescado con leche de coco, pimientos y aceite de dendê.'),
    ('dish', 'brigadeiro', 'brigadeiro', 'brigadeiro', 'Brazilian chocolate fudge ball rolled in sprinkles.', 'Docinho brasileiro de chocolate enrolado em granulado.', 'Dulce brasileño de chocolate rebozado en granas.'),
    ('tool', 'whisk', 'batedor de arame (fouet)', 'batidor de varillas', 'Wire tool for beating air into eggs, cream and sauces.', 'Utensílio de arame para bater ar em ovos, creme e molhos.', 'Utensilio de varillas para batir aire en huevos, crema y salsas.'),
    ('tool', 'ladle', 'concha', 'cucharón', 'Deep spoon for serving soups and stews.', 'Colher funda para servir sopas e ensopados.', 'Cuchara honda para servir sopas y guisos.'),
    ('tool', 'mortar', 'pilão', 'mortero', 'Heavy bowl for pounding spices and pastes by hand.', 'Tigela pesada para socar temperos e pastas à mão.', 'Cuenco pesado para machacar especias y pastas a mano.'),
    ('tool', 'zester', 'ralador de cítricos', 'rallador de cítricos', 'Fine grater that shaves citrus peel without the bitter pith.', 'Ralador fino que tira a casca cítrica sem a parte branca amarga.', 'Rallador fino que saca la piel cítrica sin la parte blanca amarga.'),
    ('tool', 'skillet', 'frigideira', 'sartén', 'Flat heavy pan for frying and searing.', 'Panela rasa e pesada para fritar e selar.', 'Sartén plana y pesada para freír y sellar.'),
]

CATEGORIES = ("all", "technique", "ingredient", "dish", "tool")
DEMO = {"category": "technique", "query": ""}


def plan(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    category = str(data.get("category", "all"))
    query = str(data.get("query", "")).strip().lower()
    if category not in CATEGORIES:
        raise ValueError("unknown category: " + category)
    if len(query) > 60:
        raise ValueError("query must be at most 60 characters")
    matches = []
    for term in TERMS:
        if category != "all" and term[0] != category:
            continue
        haystack = " ".join(term[1:]).lower()
        if query and query not in haystack:
            continue
        matches.append(term)
    warnings = [] if matches else ["no_match"]
    first = matches[0] if matches else ("", "—", "—", "—", "—", "—", "—")
    return {
        "category": category,
        "query": query,
        "count": len(matches),
        "total_terms": len(TERMS),
        "matches": " · ".join(f"{t[1]} = {t[2]} = {t[3]}" for t in matches) or "—",
        "first_en": first[1],
        "first_pt": first[2],
        "first_es": first[3],
        "definition_en": first[4],
        "definition_pt": first[5],
        "definition_es": first[6],
        "warnings": warnings,
    }
