import sqlite3
import os
import shutil
import urllib.parse
import glob
data_path = os.path.expanduser('~') + r"\AppData\Local\Google\Chrome\User Data\Default\History"
temp_path = os.path.expanduser('~') + r"\AppData\Local\Temp\ChromeHistory_Copy"

base_path = os.path.expanduser('~') + r"\AppData\Roaming\Mozilla\Firefox\Profiles"


profiles = glob.glob(os.path.join(base_path, "*.default-release"))
if not profiles:
    profiles = glob.glob(os.path.join(base_path, "*.default"))
profile_path = profiles[0]
db_file = os.path.join(profile_path, "places.sqlite")

def read_firefox_history():
    if not os.path.exists(db_file):
        print(f"File not found in: {db_file}")
        return

    try:
        shutil.copy2(db_file, temp_path)

        conn = sqlite3.connect(temp_path)
        cursor = conn.cursor()

        # 2. Inna nazwa tabeli (moz_places) i inna kolumna czasu (last_visit_date)
        query = "SELECT url FROM moz_places ORDER BY last_visit_date DESC LIMIT 1000"

        cursor.execute(query)
        results = cursor.fetchall()

        for row in results:
            url = row[0]

            if url and "diki.pl" in url:
                if "?q=" in url:
                    split_url = url.split("?q=")
                    raw_word = split_url[1].split("&")[0]
                    print(urllib.parse.unquote_plus(raw_word))

        conn.close()

    except Exception as e:
        print(f"Error: {e}")

    finally:
        if os.path.exists(temp_path):
            try:
                os.remove(temp_path)
            except:
                pass

def read_chrome_history():
    if not os.path.exists(data_path):
        print(f"Not found history file in : {data_path}")
        return

    try:
        # 3. Kopiowanie pliku (aby ominąć blokadę, gdy przeglądarka działa)
        shutil.copy2(data_path, temp_path)

        # 4. Połączenie z bazą danych (kopią)
        conn = sqlite3.connect(temp_path)
        cursor = conn.cursor()

        # 5. Wykonanie zapytania SQL
        # Tabela w Chrome nazywa się zazwyczaj 'urls'
        query = "SELECT url, title, visit_count FROM urls ORDER BY last_visit_time DESC LIMIT 1000"

        cursor.execute(query)
        results = cursor.fetchall()

        for row in results:
            url = row[0]
            if "diki" in url:
                split_url = url.split("?q=")

                print(urllib.parse.unquote_plus(split_url[1]))
        conn.close()




    except Exception as e:
        print(f"Wystąpił błąd: {e}")

    finally:
        if os.path.exists(temp_path):
            try:
                os.remove(temp_path)
            except:
                pass


if __name__ == "__main__":
    read_chrome_history()
    read_firefox_history()
