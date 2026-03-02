import requests
from bs4 import BeautifulSoup
import time

# Configuration Moodle
MOODLE_BASE_URL = "http://www.ericm.fr/elearning"
LOGIN_URL = f"{MOODLE_BASE_URL}/login/index.php"

# Identifiants
USERNAME = "IDENTIFIANT" #à changer
PASSWORD = "MOTDEPASSE" #à changer

# Liste des URLs des pages de cours à scraper
COURSE_URLS = [
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=795&startlastseen=no",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=796",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=797",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=798",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=824",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=804",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=806",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=805",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=807",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=808",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=809",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=810",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=815",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=816",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=817",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=818",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=819",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=820",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=821",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=822",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=823", 
#   AD
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=795&startlastseen=no",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=796",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=797",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=798",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=824",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=804",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=805",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=806",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=807",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=809",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=810",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=815",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=816",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=817",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=818",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=819",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=820",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=821",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=353&pageid=823",
#   Permissions NTFS
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=385",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=385&pageid=1191",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=385&pageid=1192",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=385&pageid=1193",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=385&pageid=1195",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=385&pageid=1197",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=385&pageid=1198",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=385&pageid=1200",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=385&pageid=1201",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=385&pageid=1202",
#   Groupes sécurité/distribution
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1169",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1170",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1171",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1172",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1173",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1174",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1175",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1176",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1177",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1178",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1179",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1181",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1183",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1186",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1187",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=384&pageid=1189",
#   Commande PS1 : Gestion groupes
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=383&pageid=1159&startlastseen=no",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=383&pageid=1160",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=383&pageid=1164",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=383&pageid=1165",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=383&pageid=1166",
#   Groupes Sécurité : AGDLP/AGLP
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=379&pageid=1086&startlastseen=no",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=379&pageid=1087",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=379&pageid=1088",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=379&pageid=1094",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=379&pageid=1095",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=379&pageid=1096",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=379&pageid=1098",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=379&pageid=1099",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=379&pageid=1100",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=379&pageid=1101",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=379&pageid=1102",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=379&pageid=1103",
#   GPO : Ciblage/Déploiement
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=381&pageid=1122&startlastseen=no",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=381&pageid=1123",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=381&pageid=1124",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=381&pageid=1126",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=381&pageid=1128",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=381&pageid=1129",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=381&pageid=1132",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=381&pageid=1134",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=381&pageid=1136",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=381&pageid=1137",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=381&pageid=1139",
#   GPO : Sécurité/Optimisation
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=380",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=380&pageid=1105",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=380&pageid=1106",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=380&pageid=1108",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=380&pageid=1110",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=380&pageid=1112",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=380&pageid=1113",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=380&pageid=1114",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=380&pageid=1116",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=380&pageid=1118",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=380&pageid=1120",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=380&pageid=1121",
#   DFS : Fichiers partagé
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=402&pageid=1249&startlastseen=no",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=402&pageid=1250",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=402&pageid=1251",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=402&pageid=1252",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=402&pageid=1254",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=402&pageid=1256",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=402&pageid=1257",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=402&pageid=1259",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=402&pageid=1260",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=402&pageid=1261",
#   pfSense : Mise en œuvre
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=411",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=411&pageid=1290",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=411&pageid=1291",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=411&pageid=1293",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=411&pageid=1294",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=411&pageid=1295",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=411&pageid=1297",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=411&pageid=1298",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=411&pageid=1300",
#   Pare-feu (pfsense)
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1315",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1316",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1317",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1318",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1319",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1320",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1322",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1323",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1324",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1326",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1327",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1328",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1329",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1331",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1332",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=414&pageid=1333",
#   Serveur RAID
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1509&startlastseen=no",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1510",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1511",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1513",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1514",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1515",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1517",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1518",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1520",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1521",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1523",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1524",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1526",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1528",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1530",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=498&pageid=1532",
#   LAMP
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=461&pageid=1370&startlastseen=no",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=461&pageid=1371",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=461&pageid=1372",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=461&pageid=1374",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=461&pageid=1375",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=461&pageid=1377",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=461&pageid=1378",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=461&pageid=1380",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=461&pageid=1382",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=461&pageid=1383",
#   Serveur Apache Serveur
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1384&startlastseen=no",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1385",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1386",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1387",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1388",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1389",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1392",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1393",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1394",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1395",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1397",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1398",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1402",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1400",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=462&pageid=1401",
#   Bases de données
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=468&pageid=1403&startlastseen=no",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=468&pageid=1404",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=468&pageid=1405",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=468&pageid=1406",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=468&pageid=1408",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=468&pageid=1409",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=468&pageid=1410",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=468&pageid=1411",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=468&pageid=1413",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=468&pageid=1415",
#   ITIL, gestion service IT
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=524&pageid=1690",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=524&pageid=1691",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=524&pageid=1693",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=524&pageid=1694",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=524&pageid=1695",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=524&pageid=1697",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=524&pageid=1698",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=524&pageid=1700",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=524&pageid=1701",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=524&pageid=1703",
#   GLPI
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=544&pageid=1769&s,tartlastseen=no",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=544&pageid=1770",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=544&pageid=1771",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=544&pageid=1772",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=544&pageid=1774",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=544&pageid=1775",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=544&pageid=1777",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=544&pageid=1779",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=544&pageid=1781",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=551",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=551&pageid=1783",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=551&pageid=1784",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=551&pageid=1786",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=551&pageid=1788",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=551&pageid=1790",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=551&pageid=1792",
#   Pfsense sur Proxmox
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=457&chapterid=155",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=457&chapterid=156",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=457&chapterid=157",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=457&chapterid=158",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=457&chapterid=159",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=457&chapterid=160",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=457&chapterid=161",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=457&chapterid=162",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=457&chapterid=163",
#   Zabbix
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1794",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1795",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1796",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1797",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1797",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1802",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1803",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1804",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1805",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1810",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1812",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1813",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1814",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1819",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1820",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1822",
    f"{MOODLE_BASE_URL}/mod/lesson/view.php?id=557&pageid=1827",
#Réference E6
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561"
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=395",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=396",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=397",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=398",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=399",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=400",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=401",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=402",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=403",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=404",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=405",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=406",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=407",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=408",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=409",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=410",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=411",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=412",
    f"{MOODLE_BASE_URL}/mod/book/view.php?id=561&chapterid=413",

]


def login_to_moodle(session):
    """
    Se connecte à Moodle en capturant correctement les cookies.
    """
    session.headers.update({
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8',
        'Accept-Language': 'fr-FR,fr;q=0.9',
    })
    
    print("[LOGIN] Connexion à Moodle...")
    
    # Étape 1 : Charger la page de login pour obtenir les cookies initiaux
    print("[DEBUG] Chargement de la page de login...")
    login_page = session.get(LOGIN_URL)
    soup = BeautifulSoup(login_page.content, 'html.parser')
    
    # Étape 2 : Extraire le logintoken
    token_input = soup.find('input', {'name': 'logintoken'})
    if not token_input:
        print("[WARNING] logintoken introuvable, tentative sans token...")
        token = None
    else:
        token = token_input['value']
        print(f"[DEBUG] Token trouvé: {token[:20]}...")
    
    # Étape 3 : Préparer les données de connexion
    login_data = {
        'username': USERNAME,
        'password': PASSWORD,
        'rememberusername': '1',  # Se souvenir de l'utilisateur
    }
    
    if token:
        login_data['logintoken'] = token
    
    # Étape 4 : Envoyer la requête de connexion
    print("[DEBUG] Envoi des identifiants...")
    response = session.post(
        LOGIN_URL,
        data=login_data,
        allow_redirects=True  # Suivre les redirections
    )
    
    # Étape 5 : Vérifier la connexion
    print(f"[DEBUG] URL après login: {response.url}")
    print(f"[DEBUG] Cookies: {len(session.cookies)} cookie(s)")
    
    # Afficher les noms des cookies (pour debug)
    cookie_names = [cookie.name for cookie in session.cookies]
    print(f"[DEBUG] Noms des cookies: {cookie_names}")
    
    # Vérifier si on est toujours sur la page de login
    if "login" in response.url:
        print("[ERREUR] Toujours sur la page de login - identifiants incorrects ?")
        # Sauvegarder la page pour inspection
        with open('debug_login.html', 'w', encoding='utf-8') as f:
            f.write(response.text)
        print("[DEBUG] Page de réponse sauvegardée dans debug_login.html")
        return False
    
    # Vérifier qu'on a le cookie de session Moodle (MoodleSession)
    if not any('moodlesession' in cookie.name.lower() for cookie in session.cookies):
        print("[WARNING] Cookie MoodleSession introuvable")
        print("[DEBUG] Tentative de continuer quand même...")
    
    print("[OK] Connecté avec succès")
    return True


def scrape_page(session, url):
    """
    Scrape le contenu d'une page Moodle avec debug avancé.
    """
    try:
        print(f"[SCRAPE] {url}")
        response = session.get(url, allow_redirects=True)
        
        if response.status_code == 404:
            print(f"[ERREUR] Page introuvable (404) - Vérifiez l'URL")
            return None
        
        if "login" in response.url.lower():
            print(f"[ERREUR] Redirigé vers la page de connexion - Session expirée ?")
            return None
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        with open('debug_page.html', 'w', encoding='utf-8') as f:
            f.write(soup.prettify())
        
        selectors = [
            ('div', {'role': 'main'}),
            ('div', {'class': 'content'}),
            ('div', {'class': 'lesson-content'}),
            ('div', {'class': 'page-content'}),
            ('div', {'id': 'region-main'}),
            ('div', {'id': 'page'}),
        ]
        
        for tag, attrs in selectors:
            content_div = soup.find(tag, attrs)
            if content_div:
                text = content_div.get_text(separator='\n', strip=True)
                if len(text) > 100:
                    print(f"[OK] Contenu trouvé avec : <{tag} {attrs}>")
                    return text
        
        print(f"[WARNING] Aucun sélecteur n'a fonctionné")
        return None
    
    except Exception as e:
        print(f"[ERREUR] {url} : {e}")
        return None


def main():
    """
    Fonction principale : connexion + scraping.
    """
    session = requests.Session()
    
    if not login_to_moodle(session):
        return
    
    all_content = []
    
    for url in COURSE_URLS:
        content = scrape_page(session, url)
        
        if content:
            all_content.append(f"\n--- PAGE: {url} ---\n{content}")
        
        time.sleep(1)
    
    if all_content:
        with open('moodle_courses.txt', 'w', encoding='utf-8') as f:
            f.write("\n\n".join(all_content))
        
        print(f"\n{len(all_content)} pages sauvegardées dans 'moodle_courses.txt'")
        print(f"Total : {len(''.join(all_content))} caractères")
    else:
        print("Aucun contenu récupéré")


if __name__ == '__main__':
    main()