# Struktury Danych w Pythonie (Listy, Kolejka, Stos) + GUI

Projekt implementujący klasyczne dynamiczne struktury danych w języku Python wraz z interaktywną aplikacją okienkową wykonaną w bibliotece `tkinter`.

## Struktura projektu

* **`test.py`** – moduł zawierający definicje klas struktur danych (`Node`, listy liniowe, listy cykliczne, kolejka oraz stos)
* **`main.py`** – aplikacja graficzna (GUI) pozwalająca na interaktywne testowanie oraz wizualizację stanu wszystkich struktur w czasie rzeczywistym (węzły, wskaźniki `HEAD`/`TAIL`, strzałki kierunkowe oraz pętle cyklu).

## Zaimplementowane struktury

1. **`SinglyLinkedList`** – lista jednokierunkowa (wskaźniki `head`, `tail`, `next_node`).
2. **`DoublyLinkedList`** – lista dwukierunkowa dziedzicząca po `SinglyLinkedList` (dodatkowy wskaźnik `previous_node` oraz odczyt od końca `to_list_reverse()`).
3. **`CircularSinglyLinkedList`** – cykliczna lista jednokierunkowa (ostatni węzeł wskazuje na `head`).
4. **`CircularDoublyLinkedList`** – cykliczna lista dwukierunkowa (zamknięty cykl w obu kierunkach).
5. **`QueueFIFO`** – kolejka typu *First In, First Out* zrealizowana w oparciu o kompozycję z `SinglyLinkedList` (`enqueue`, `dequeue`).
6. **`StackLIFO`** – stos typu *Last In, First Out* zrealizowany w oparciu o kompozycję z `SinglyLinkedList` (`push`, `pop`).

## Wymagania i uruchomienie

Projekt korzysta wyłącznie ze standardowej biblioteki języka Python i nie wymaga instalowania żadnych zewnętrznych pakietów.

* **Wymagania:** Python 3.10 lub nowszy (z wbudowanym modułem `tkinter`).

1. Pobierz pliki `test.py` oraz `main.py` do jednego katalogu.
2. Uruchom aplikację okienkową z poziomu terminala:

```bash
python main.py
```

## Testy

### Test 1: Usuwanie pierwszego wystąpienia wartości oraz obsługa duplikatów (`SinglyLinkedList`)
* **Cel:** Sprawdzenie, czy metoda `remove_value(value)` usuwa wyłącznie pierwsze napotkane wystąpienie szukanej liczby i zwraca jej wartość, a dla nieistniejącego elementu zwraca `None`.
* **Przebieg:**
  1. Dodanie kolejno elementów: `10` (na koniec), `5` (na początek), `20` (na koniec), `10` (na koniec) → stan listy: `[5, 10, 20, 10]`.
  2. Wywołanie `remove_value(10)`.
  3. Wywołanie `remove_value(99)`.
* **Oczekiwany rezultat:** Pierwsze wywołanie zwraca `10` i pozostawia drugi duplikat na końcu (`[5, 20, 10]`). Drugie wywołanie zwraca `None` bez zmiany zawartości listy.

### Test 2: Zachowanie kolejności FIFO w kolejce (`QueueFIFO`)
* **Cel:** Weryfikacja zasady *First In, First Out* (pierwszy element dodany do kolejki zostaje pobrany jako pierwszy).
* **Przebieg:**
  1. Wstawienie do pustej kolejki ciągu liczb: `4`, `9`, `2` za pomocą metody `enqueue()`.
  2. Trzykrotne wywołanie metody `dequeue()` oraz czwarte wywołanie na pustej kolejce.
* **Oczekiwany rezultat:** Kolejne wywołania `dequeue()` zwracają wartości dokładnie w kolejności dodawania: `4`, następnie `9`, następnie `2`, a czwarte wywołanie zwraca `None`.

### Test 3: Odwracanie kolejności i ciągłość cyklu (`CircularDoublyLinkedList`)
* **Cel:** Sprawdzenie poprawności wskaźników `next_node` i `previous_node` w strukturze cyklicznej oraz odczytu od końca do początku.
* **Przebieg:**
  1. Dodanie na koniec listy kolejno elementów: `7`, `8`, `9`.
  2. Wywołanie `to_list()` oraz `to_list_reverse()`.
  3. Sprawdzenie referencji `tail.next_node` oraz `head.previous_node`.
* **Oczekiwany rezultat:** `to_list()` zwraca `[7, 8, 9]`, `to_list_reverse()` zwraca `[9, 8, 7]`, a wskaźnik `tail.next_node` wskazuje na węzeł `7` (`head`), natomiast `head.previous_node` na węzeł `9` (`tail`).

## Użycie narzędzi AI

Przy tworzeniu projektu korzystałem z modelu językowego **Google Gemini** jako wsparcia przy pisaniu i sprawdzaniu kodu:
* **Wsparcie przy złożonych elementach:** Gdy kod zaczynał przerastać moje aktualne umiejętności
* **Szukanie błędów:** Wsparcie przy wyłapywaniu problemów ze skrajnymi przypadkami (np. pusta lista, pojedynczy element w liście cyklicznej czy błędy wcięć)
* **Interfejs graficzny (GUI):** • Przygotowanie prostego szkieletu okienka w tkinter oraz rysowania węzłów ze strzałkami na `Canvas`.
* **Dokumentacja:** Opracowanie struktury pliku `README.md`.

Wszystkie wygenerowane fragmenty kodu zostały samodzielnie przeanalizowane, przetestowane oraz zweryfikowane pod kątem poprawności działania.

## Autor ##
` Maksymilian Roman IO grupa 2 ` 
