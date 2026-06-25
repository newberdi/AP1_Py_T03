import requests
import json

BASE_URL = "http://localhost:5000"

def test(msg, condition):
    """Вспомогательная функция: выводит PASS или FAIL."""
    if condition:
        print(f"  ✅ PASS: {msg}")
    else:
        print(f"  ❌ FAIL: {msg}")

def run_tests():
    print("=" * 60)
    print("ТЕСТЫ API КРЕСТИКИ-НОЛИКИ")
    print("=" * 60)

    # ----------------------------------------------------------------
    # ТЕСТ 1: Создание игры
    # ----------------------------------------------------------------
    print("\n>>> Тест 1: Создание игры (POST /game)")

    resp = requests.post(f"{BASE_URL}/game")
    test("Код ответа 201 (Created)", resp.status_code == 201)

    data = resp.json()
    test("Ответ содержит 'id'", "id" in data)
    test("Ответ содержит 'board'", "board" in data)
    test("Поле 3x3 и пустое", data["board"]["grid"] == [[0,0,0],[0,0,0],[0,0,0]])

    game_id = data["id"]
    print(f"     ID игры: {game_id}")

    # ----------------------------------------------------------------
    # ТЕСТ 2: Некорректный ход — тело не JSON
    # ----------------------------------------------------------------
    print("\n>>> Тест 2: Тело запроса не JSON")

    # Отправляем запрос БЕЗ заголовка Content-Type: application/json
    resp = requests.post(
        f"{BASE_URL}/game/{game_id}",
        data="это не json",
        headers={"Content-Type": "text/plain"}
    )
    test("Код ответа 400", resp.status_code == 400)

    # Проверяем, что ответ — JSON
    try:
        error_data = resp.json()
        test("Сообщение об ошибке", "error" in error_data)
    except Exception:
        test("Сообщение об ошибке", False)

    # ----------------------------------------------------------------
    # ТЕСТ 3: Некорректный ход — отсутствует board
    # ----------------------------------------------------------------
    print("\n>>> Тест 3: Отсутствует поле 'board'")

    resp = requests.post(
        f"{BASE_URL}/game/{game_id}",
        json={"id": game_id}
    )
    test("Код ответа 400", resp.status_code == 400)
    test("Описание ошибки", "board" in resp.json()["error"].lower())

    # ----------------------------------------------------------------
    # ТЕСТ 4: UUID в URL не совпадает с UUID в теле
    # ----------------------------------------------------------------
    print("\n>>> Тест 4: UUID в URL и теле не совпадают")

    resp = requests.post(
        f"{BASE_URL}/game/{game_id}",
        json={
            "id": "00000000-0000-0000-0000-000000000000",
            "board": {"grid": [[0,0,0],[0,0,0],[0,0,0]]}
        }
    )
    test("Код ответа 400", resp.status_code == 400)
    test("Ошибка про UUID", "UUID" in resp.json()["error"])

    # ----------------------------------------------------------------
    # ТЕСТ 5: Игра не найдена (несуществующий UUID)
    # ----------------------------------------------------------------
    print("\n>>> Тест 5: Игра с UUID не найдена")

    fake_id = "11111111-1111-1111-1111-111111111111"
    resp = requests.post(
        f"{BASE_URL}/game/{fake_id}",
        json={
            "id": fake_id,
            "board": {"grid": [[0,0,0],[0,0,0],[0,0,0]]}
        }
    )
    test("Код ответа 404", resp.status_code == 404)
    test("Ошибка 'не найдена'", "не найдена" in resp.json()["error"])

    # ----------------------------------------------------------------
    # ТЕСТ 6: Правильный ход игрока
    # ----------------------------------------------------------------
    print("\n>>> Тест 6: Правильный ход игрока (X в центр)")

    resp = requests.post(
        f"{BASE_URL}/game/{game_id}",
        json={
            "id": game_id,
            "board": {"grid": [[0,0,0],[0,1,0],[0,0,0]]}
        }
    )
    test("Код ответа 200", resp.status_code == 200)

    data = resp.json()
    # После хода игрока компьютер должен поставить -1
    flat = [cell for row in data["board"]["grid"] for cell in row]
    player_count = flat.count(1)
    computer_count = flat.count(-1)
    test("На доске 1 крестик", player_count == 1)
    test("На доске 1 нолик (ход компьютера)", computer_count == 1)

    # ----------------------------------------------------------------
    # ТЕСТ 7: Некорректный ход — 0 изменений
    # ----------------------------------------------------------------
    print("\n>>> Тест 7: Отправка той же доски (0 изменений)")

    current_grid = data["board"]["grid"]
    resp = requests.post(
        f"{BASE_URL}/game/{game_id}",
        json={
            "id": game_id,
            "board": {"grid": current_grid}
        }
    )
    test("Код ответа 400", resp.status_code == 400)
    test("Ошибка про '0' ходов", "найдено 0" in resp.json()["error"])

    # ----------------------------------------------------------------
    # ТЕСТ 8: Некорректный ход — изменена клетка компьютера
    # ----------------------------------------------------------------
    print("\n>>> Тест 8: Изменение клетки компьютера")

    # Меняем -1 на 1
    bad_grid = [list(row) for row in current_grid]
    for i in range(3):
        for j in range(3):
            if bad_grid[i][j] == -1:
                bad_grid[i][j] = 1
                break
        else:
            continue
        break

    resp = requests.post(
        f"{BASE_URL}/game/{game_id}",
        json={
            "id": game_id,
            "board": {"grid": bad_grid}
        }
    )
    test("Код ответа 400", resp.status_code == 400)
    test("Ошибка про клетку", "была -1, стала 1" in resp.json()["error"])

    # ----------------------------------------------------------------
    # ТЕСТ 9: Некорректный ход — 2 изменения
    # ----------------------------------------------------------------
    print("\n>>> Тест 9: Два изменения за ход")

    # Создаём новую игру
    new_resp = requests.post(f"{BASE_URL}/game")
    new_id = new_resp.json()["id"]
    # Делаем правильный первый ход
    first_move = requests.post(
        f"{BASE_URL}/game/{new_id}",
        json={"id": new_id, "board": {"grid": [[1,0,0],[0,0,0],[0,0,0]]}}
    )

    # Берём АКТУАЛЬНУЮ доску после хода компьютера
    current_grid = first_move.json()["board"]["grid"]

    # Теперь делаем ДВА изменения относительно АКТУАЛЬНОЙ доски
    bad_grid = [list(row) for row in current_grid]

    # Находим две пустые клетки и ставим туда 1
    count = 0
    for i in range(3):
        for j in range(3):
            if bad_grid[i][j] == 0 and count < 2:
                bad_grid[i][j] = 1
                count += 1

    resp = requests.post(
        f"{BASE_URL}/game/{new_id}",
        json={
            "id": new_id,
            "board": {"grid": bad_grid}
        }
    )
    test("Код ответа 400", resp.status_code == 400)
    test("Ошибка про '2' хода", "найдено 2" in resp.json()["error"])

    # ----------------------------------------------------------------
    # ТЕСТ 10: Несколько игр одновременно
    # ----------------------------------------------------------------
    print("\n>>> Тест 10: Две одновременные игры")

    resp1 = requests.post(f"{BASE_URL}/game")
    resp2 = requests.post(f"{BASE_URL}/game")

    id1 = resp1.json()["id"]
    id2 = resp2.json()["id"]

    test("У игр разные UUID", id1 != id2)

    # Ход в первой игре
    r1 = requests.post(
        f"{BASE_URL}/game/{id1}",
        json={"id": id1, "board": {"grid": [[1,0,0],[0,0,0],[0,0,0]]}}
    )
    test("Игра 1: ход принят", r1.status_code == 200)
    test("Игра 1: есть board в ответе", "board" in r1.json())

    # Ход во второй игре
    r2 = requests.post(
        f"{BASE_URL}/game/{id2}",
        json={"id": id2, "board": {"grid": [[0,0,0],[0,0,0],[0,0,1]]}}
    )
    test("Игра 2: ход принят", r2.status_code == 200)
    test("Игра 2: есть board в ответе", "board" in r2.json())

    # ----------------------------------------------------------------
    # ИТОГ
    # ----------------------------------------------------------------
    print("\n" + "=" * 60)
    print("ТЕСТЫ ЗАВЕРШЕНЫ")
    print("=" * 60)


if __name__ == "__main__":
    run_tests()