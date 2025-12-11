import folium
import base64
from pathlib import Path


def img_tag(path, width=250):
    """Return an <img> HTML tag with the image embedded in base64."""
    path = Path(path)
    if not path.exists():
        # If the file is missing, just return the filename as plain text
        return f"<i>Image not found: {path}</i>"
    with open(path, "rb") as f:
        data = base64.b64encode(f.read()).decode("utf-8")
    # change image/png to image/jpeg if your files are jpg
    return f'<img src="data:image/png;base64,{data}" width="{width}">'


# -----------------------------
# CAMERA LOCATION DATA
# -----------------------------
camera_locations = [
    # B1 – Church St / Alamance Rd
    {
        "group": "B1",
        "name": "Church Property",
        "lat": 36.0820,   # 36°04'55"N
        "lon": -79.4620,  # 79°27'43"W
        "parcel_id": "121433",
        "owner": "Grove Park Baptist Church",
        "type": "Church / Worship",
        "sat_img": "images/(B1)SAT_VIEW.png",
        "street_img": "images/(B1)STREET_VIEW_C.png",
    },
    {
        "group": "B1",
        "name": "Brown Building",
        "lat": 36.0825,   # 36°04'57"N
        "lon": -79.4611,  # 79°27'40"W
        "parcel_id": "121452",
        "owner": "SXCW Properties II LLC",
        "type": "Restaurant / Café",
        "sat_img": "images/(B1)SAT_VIEW.png",
        "street_img": "images/(B1)STREET_VIEW_B.png",
    },

    # B2 – Dollar General (Rauhut St)
    {
        "group": "B2",
        "name": "Dollar General - Parking Lot Pole",
        "lat": 36.1031,   # 36°06'11"N
        "lon": -79.4344,  # 79°26'04"W
        "parcel_id": "136188",
        "owner": "Thomas E Cummings Inc",
        "type": "Neighborhood Shopping Center",
        "sat_img": "images/(B2)SAT_VIEW.png",
        "street_img": "images/(B2)STREET_VIEW_P.png",
    },
    {
        "group": "B2",
        "name": "Dollar General - Building Corner",
        "lat": 36.1028,   # 36°06'10"N
        "lon": -79.4342,  # 79°26'03"W
        "parcel_id": "136203",
        "owner": "Payne Oil Co Inc",
        "type": "Commercial Garage",
        "sat_img": "images/(B2)SAT_VIEW.png",
        "street_img": "images/(B2)STREET_VIEW_P&M.png",
    },

    # B3 – Holt / S. Ireland
    {
        "group": "B3",
        "name": "Gas Station - S. Ireland",
        "lat": 36.0950,   # 36°05'41"N
        "lon": -79.4292,  # 79°25'45"W
        "parcel_id": "136981",
        "owner": "Ireland Street Food Stop Inc",
        "type": "Convenience Store",
        "sat_img": "images/(B3)SAT_VIEW.png",
        "street_img": "images/(B3)STREET_VIEW_H.png",
    },
    {
        "group": "B3",
        "name": "Holt St - Utility Pole",
        "lat": 36.0961,   # 36°05'46"N
        "lon": -79.4306,  # 79°25'50"W
        "parcel_id": "136552",
        "owner": "Holt Street Properties LLC",
        "type": "Commercial Multi-Use",
        "sat_img": "images/(B3)SAT_VIEW.png",
        "street_img": "images/(B3)STREET_VIEW_Holt.png",
    },

    # B4 – Webb Ave / Fisher
    {
        "group": "B4",
        "name": "Gas Station - Webb Ave",
        "lat": 36.1150,   # 36°06'54"N
        "lon": -79.4306,  # 79°25'50"W
        "parcel_id": "140304",
        "owner": "Lee Yoon Hee Revocable Trust",
        "type": "Convenience Store / Gas",
        "sat_img": "images/(B4)SAT_VIEW.png",
        "street_img": "images/(B4)STREET_VIEW_G.png",
    },
    {
        "group": "B4",
        "name": "Church View Building",
        "lat": 36.1144,   # 36°06'52"N
        "lon": -79.4314,  # 79°25'53"W
        "parcel_id": "140281",
        "owner": "Pilgrims Rest Church",
        "type": "Church / Public Worship",
        "sat_img": "images/(B4)SAT_VIEW.png",
        "street_img": "images/(B4)STREET_VIEW_C.png",
    },

    # B5 – Apartments / Shopping Center
    {
        "group": "B5",
        "name": "Signature Apartments",
        "lat": 36.0714,   # 36°04'17"N
        "lon": -79.5033,  # 79°30'12"W
        "parcel_id": "112658",
        "owner": "Signature Burlington LLC",
        "type": "Apartments (40+ Units)",
        "sat_img": "images/(B5)SAT_VIEW.png",
        "street_img": "images/(B5)STREET_VIEW_AB.png",
    },
    {
        "group": "B5",
        "name": "Shopping Center Pole",
        "lat": 36.0706,   # 36°04'14"N
        "lon": -79.5039,  # 79°30'14"W
        "parcel_id": "112485",
        "owner": "Alamance HS TIC LLC & Etal",
        "type": "Shopping Center",
        "sat_img": "images/(B5)SAT_VIEW.png",
        "street_img": "images/(B5)STREET_VIEW_P.png",
    }
]

# -----------------------------
# CREATE MAP CENTER
# -----------------------------
avg_lat = sum(c["lat"] for c in camera_locations) / len(camera_locations)
avg_lon = sum(c["lon"] for c in camera_locations) / len(camera_locations)

m = folium.Map(location=[avg_lat, avg_lon], zoom_start=12)

# -----------------------------
# ADD MARKERS WITH IMAGE POPUPS
# -----------------------------
for cam in camera_locations:
    sat_html = img_tag(cam["sat_img"])
    street_html = img_tag(cam["street_img"])

    popup_html = f"""
    <b>{cam['group']} – {cam['name']}</b><br>
    <b>Coordinates:</b> {cam['lat']}, {cam['lon']}<br>
    <b>Parcel ID:</b> {cam['parcel_id']}<br>
    <b>Owner:</b> {cam['owner']}<br>
    <b>Property Type:</b> {cam['type']}<br><br>
    <b>Satellite View:</b><br>
    {sat_html}<br><br>
    <b>Street View:</b><br>
    {street_html}
    """

    folium.Marker(
        [cam["lat"], cam["lon"]],
        popup=folium.Popup(popup_html, max_width=450),
        tooltip=f"{cam['group']} – {cam['name']}",
        icon=folium.Icon(color="blue", icon="camera", prefix="fa"),
    ).add_to(m)

m.save("index.html")
print("Map saved as index.html")
