"""Translate e-Studentski Servis selections into Mjob leaf-category IDs.

These are curated semantic correspondences, not identical classifications.
Whole groups use the union of their mapped children. Empty mappings mean
no sufficiently clear equivalent was found in the supplied Mjob catalogue.
No title-keyword guessing or unrestricted fallback is used.
"""

from sources.studentski.categories import category_groups

# Each entry is: original category code -> corresponding Mjob leaf IDs.
child_category_ids = {
    # Serving food and drinks.
    "A821": {303, 1482},
    "A104": {301, 302, 303, 305, 307, 308, 309, 1463, 1482, 1486},
    "A164": {301, 302, 303, 305, 307, 308, 309, 1463, 1482, 1486},
    # Sales.
    "A022": {756}, "A014": {762}, "A841": {771},
    "A064": {758}, "A065": {775}, "A083": {859},
    "A116": {804}, "A076": {817, 819, 818, 839, 1432, 1632},
    # Physical work.
    "A006": {1571}, "A010": {1562, 1563, 1564, 1565},
    "A009": {1162, 1597}, "A023": {1186, 1189, 1256},
    "A024": {153, 1461}, "A036": {1261},
    "A028": {486, 1280, 1233, 1234, 1235, 1236},
    "A033": {1208, 1210, 1211, 1266, 1267, 1268, 1269},
    "A158": {1216, 1217}, "A142": {1272}, "A051": {1222},
    "A067": {167, 1233, 1235}, "A842": set(),
    "A094": {1234, 1236}, "A098": {1287}, "A110": {1280},
    "A126": {1292}, "A836": set(),
    # Field work and delivery.
    "A018": {1014}, "A043": {171, 172}, "A062": {177},
    "A063": {1132, 1134}, "A084": {161, 172, 178, 180},
    "A085": {178}, "A086": {180}, "A159": {164, 165},
    # Computing. Mjob combines data entry and processing under 83.
    "A832": {370}, "A210": {347}, "A055": {83},
    "A078": {361, 1484}, "A090": {370, 374, 375, 378},
    "A095": {375},
    # Hospitality and tourism.
    "A822": {1297, 1602, 1603, 1604, 1605, 1606, 1607, 1639},
    "A032": {313, 317, 319, 320, 326, 1462, 1481, 1487},
    "A130": {1299, 1304, 1490, 1608, 1638},
    "A075": {1297}, "A118": {313, 1481}, "A161": {1302},
    "A160": {1352}, "A070": {1604, 1605},
    # Specialist work.
    "A826": {1571}, "A008": {667}, "A019": {1573, 1574},
    "A835": {149, 150}, "A852": set(),
    "A834": {1456}, "A133": {918, 919, 920, 924, 1460},
    "A027": set(), "A833": set(), "A824": {484, 920, 1228},
    "A837": {1178}, "A045": {679}, "A047": {947, 1456},
    "A139": {954}, "A052": {606, 607, 608, 958, 961, 964, 1492, 1523},
    "A054": {1144}, "A143": {947, 1456}, "A136": {1018, 1019},
    "A073": {1030, 1031, 1033, 1103}, "A079": {364, 367},
    "A152": {875, 890}, "A082": {1578, 1580}, "A088": {1576},
    "A074": {1567}, "A099": {1121}, "A851": {377, 1121},
    "A831": set(), "A103": {1354},
    "A844": {1160, 1096, 1228, 1274, 1478, 485, 487, 1169, 1185, 1226, 1246, 1281},
    "A846": {1160, 1096, 1228, 1274, 1478, 485, 487, 1169, 1185, 1226, 1246, 1281},
    "A105": {1048}, "A106": {1078}, "A114": {669, 1145, 1588},
    "A156": set(), "A155": {1128, 1456}, "A124": {1110, 890},
    # Promotions.
    "A011": {761, 830}, "A013": {180}, "A017": {768},
    "A829": {783, 784}, "A080": {824, 830},
    # Customer service.
    "A003": {581, 1531}, "A096": {1343, 1344, 1349, 1464},
    "A150": {772, 822}, "A839": {840}, "A838": {1630, 1631},
    "A015": {56, 1088}, "A037": {1322, 1324}, "A163": {1517},
    "A119": {56, 1088}, "A092": {386, 1094, 1095, 1120},
    "A108": {54},
    # Marketing and surveys.
    "A002": {754, 755, 823}, "A004": {78, 446}, "A005": {446},
    "A042": {50}, "A041": {788, 792}, "A071": {820},
    "A109": {1494}, "A113": {858, 1497},
    # Teaching and care of children.
    "A115": {638, 639}, "A825": {1519, 1520, 1521},
    "A025": {671}, "A038": {673, 701}, "A049": {681, 713},
    "A068": {686, 687, 688},
    "A072": {691, 693, 694, 696, 719}, "A125": {699},
    "A112": {707, 708}, "A121": {723}, "A077": {725},
    "A120": {732, 733, 734}, "A122": {1525},
    # Light work.
    "A061": {1558}, "A012": {417}, "A149": {1155},
    "A840": {767, 1471, 1528}, "A029": set(), "A026": set(),
    "A650": {448}, "A100": {453}, "A044": {486},
    "A046": set(), "A060": {587}, "A050": {601, 602, 1522},
    "A059": {456}, "A827": {664}, "A066": {464},
    "A144": {145, 153}, "A854": {176, 177, 178, 179},
    "A678": {663}, "A093": {1592}, "A097": {1189},
    "A101": {525}, "A141": {968}, "A107": set(),
    "A151": {540, 541, 542, 543}, "A134": set(),
    "A127": {562, 565}, "A132": {524},
    # Administration.
    "A001": {26, 28}, "A007": {5, 7}, "A853": {40},
    "A016": {12}, "A031": {18, 19}, "A830": set(),
    "A040": {23}, "A849": set(), "A058": {983, 995},
    "A135": {77, 86, 1584}, "A081": {45}, "A154": {156},
    "A138": {29, 1496}, "A117": {58}, "A123": {83}, "A140": {89, 91},
    # Design.
    "A030": {1124, 1125}, "A034": {334, 335}, "A153": set(),
    "A069": {334, 335}, "A056": {331, 334, 335, 381},
    "A091": {381, 383, 384, 727, 1096},
    # Healthcare. General laboratory work is intentionally excluded here.
    "A147": {1615, 1616}, "A020": {1379}, "A021": set(),
    "A148": {1383, 1394}, "A157": {1310, 1311},
    "A146": {1370, 1371, 1373, 1375, 1376, 1383, 1384, 1388, 1394, 1395, 1396, 1397, 1398, 1400, 1401, 1406, 1612, 1613},
    "A039": {1400}, "A848": set(), "A850": set(),
    "A145": {650, 651, 652, 654, 655, 656}, "A162": {659},
    "A048": {1401}, "A053": {1618}, "A847": {1618},
    "A843": set(), "A102": {1406}, "A087": {1619}, "A131": set(),
}


# Build whole-group selections from the mapped children instead of using
# Mjob's broader parent groups, which often include unrelated job types.
mjob_category_ids = dict(child_category_ids)
for group_code, group in category_groups.items():
    mjob_category_ids[group_code] = set().union(
        *(child_category_ids[code] for code in group["children"])
    )


def get_unmapped_category_codes(category_codes):
    """Return explicit selections with no Mjob equivalent.

    Children included with their selected whole group do not block that group.
    A whole group covers only its mapped children, not every Mjob category.
    """
    selected = set(category_codes)
    unknown = selected - mjob_category_ids.keys()
    if unknown:
        raise ValueError("Unknown category codes: " + ", ".join(sorted(unknown)))

    covered_children = {
        child_code
        for group_code, group in category_groups.items()
        if group_code in selected
        for child_code in group["children"]
    }
    return {
        code for code in selected - covered_children
        if not mjob_category_ids[code]
    }


def get_mjob_category_ids(category_codes):
    """Return matching leaf IDs; None means no category restriction.

    An explicitly selected unsupported subcategory raises an error. The caller
    must report this limitation and can still search e-Studentski Servis.
    """
    if not category_codes:
        return None

    unsupported = get_unmapped_category_codes(category_codes)
    if unsupported:
        names = {
            code: name
            for group in category_groups.values()
            for code, name in group["children"].items()
        }
        raise ValueError(
            "No clear Mjob equivalent for: "
            + ", ".join(names.get(code, code) for code in sorted(unsupported))
        )

    return set().union(*(mjob_category_ids[code] for code in category_codes))


def matches_mjob_category(job, selected_ids):
    if selected_ids is None:
        return True

    work_type = job["information"].get("workType")
    while work_type:
        if work_type["id"] in selected_ids:
            return True
        work_type = work_type.get("item")
    return False


# Mjob parent IDs used to narrow API requests before precise local filtering.
mjob_parent_leaf_ids = {
    # Administracija, anketiranje
    1: {3, 5, 7, 12, 16, 18, 19, 20, 26, 28, 29, 37, 50, 51, 54, 56, 58, 64, 65, 77, 78, 83, 86, 89, 91, 446, 1496, 1584},
    # Distribucija, logistika
    140: {142, 145, 149, 150, 153, 156, 158, 160, 161, 164, 165, 167, 171, 172, 176, 177, 178, 179, 180, 184, 185, 186, 187, 188, 189, 190, 191, 1461, 1502, 1636, 1637},
    # Gostinstvo, živilstvo
    299: {301, 302, 303, 305, 307, 308, 309, 313, 316, 317, 319, 320, 326, 1462, 1463, 1471, 1481, 1482, 1486, 1487, 1528, 1529, 1530},
    # Informatika, oblikovanje, dizajn
    329: {331, 334, 335, 344, 347, 361, 364, 367, 370, 374, 375, 377, 378, 381, 383, 384, 386, 1484},
    # Proizvodnja, fizična dela
    390: {417, 427, 428, 448, 453, 456, 464, 484, 486, 522, 523, 524, 525, 540, 541, 542, 543, 559, 560, 562, 565, 1151, 1155, 1162, 1172, 1173, 1178, 1179, 1180, 1184, 1186, 1189, 1216, 1217, 1222, 1229, 1233, 1234, 1235, 1236, 1247, 1251, 1252, 1253, 1256, 1261, 1272, 1280, 1287, 1292, 1508, 1509, 1596, 1597},
    # Nastopanje, animacija
    579: {581, 586, 587, 590, 601, 602, 606, 607, 608, 620, 623, 635, 958, 959, 961, 964, 968, 1492, 1517, 1522, 1523, 1524, 1531},
    # Osebne storitve in varovanje
    636: {638, 639, 643, 645, 650, 651, 652, 654, 655, 656, 659, 661, 663, 664, 1554, 1555, 1556, 1558, 1560, 1562, 1563, 1564, 1565, 1567, 1610},
    # Izobraževanje, prevajanje, kultura, šport
    665: {667, 668, 669, 671, 673, 676, 679, 681, 686, 687, 688, 691, 693, 694, 696, 699, 701, 704, 707, 708, 713, 717, 718, 719, 721, 722, 723, 724, 725, 727, 732, 733, 734, 743, 1030, 1031, 1033, 1103, 1430, 1519, 1520, 1521, 1525, 1569, 1571, 1573, 1574, 1576, 1578, 1579, 1580, 1590, 1591, 1592, 1594, 1599, 1600, 1626, 1641},
    # Prodaja, promocije, trženje
    752: {754, 755, 756, 757, 758, 761, 762, 767, 768, 771, 772, 773, 775, 781, 782, 783, 784, 788, 792, 804, 810, 811, 817, 818, 819, 820, 822, 823, 824, 830, 838, 839, 840, 858, 859, 947, 1432, 1456, 1458, 1494, 1497, 1532, 1601, 1632, 1642},
    # Strokovna dela
    861: {875, 890, 954, 983, 984, 992, 993, 995, 1009, 1014, 1018, 1019, 1026, 1048, 1066, 1078, 1084, 1087, 1088, 1090, 1091, 1094, 1095, 1110, 1621, 1623, 1624, 1634, 1635},
    # Mediji
    1117: {1119, 1120, 1121, 1123, 1124, 1125, 1128, 1132, 1134, 1139, 1143, 1144, 1145, 1443, 1586, 1587, 1588},
    # Turizem, igralništvo
    1293: {1295, 1297, 1299, 1302, 1304, 1310, 1311, 1314, 1322, 1324, 1343, 1344, 1349, 1352, 1354, 1464, 1468, 1490, 1602, 1603, 1604, 1605, 1606, 1607, 1608, 1627, 1628, 1630, 1631, 1638, 1639},
    # Zdravstvo, nega, farmacija
    1368: {1370, 1371, 1373, 1375, 1376, 1379, 1383, 1384, 1388, 1394, 1395, 1396, 1397, 1398, 1400, 1401, 1406, 1612, 1613, 1615, 1616, 1618, 1619},
    # Elektrotehnika, elektronika
    1446: {918, 919, 920, 924, 1460},
    # Računovodstvo, revizija
    1447: {23, 45, 1011},
    # Gradbeništvo, arhitektura, geodezija
    1448: {867, 938, 939, 1208, 1210, 1211, 1266, 1267, 1268, 1269},
    # Kadrovanje, HR
    1449: {40},
    # Strojništvo
    1451: {485, 487, 1096, 1160, 1169, 1185, 1226, 1228, 1246, 1274, 1281, 1455, 1478},
    # Finance, bančništvo
    1540: {1547, 1548, 1549, 1550, 1551, 1552, 1553},
    # Zavarovalništvo
    1581: {1583, 1611},
}


def build_mjob_category_params(selected_ids):
    if selected_ids is None:
        return {}

    parent_ids = {
        parent_id
        for parent_id, leaf_ids in mjob_parent_leaf_ids.items()
        if selected_ids & leaf_ids
    }
    known_ids = set().union(*mjob_parent_leaf_ids.values())
    if not selected_ids or not selected_ids <= known_ids:
        raise ValueError("Mjob category IDs are empty or unknown.")

    return {"workTypeIds": ",".join(str(i) for i in sorted(parent_ids))}
