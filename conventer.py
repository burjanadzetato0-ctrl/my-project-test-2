def calculate_budget(income, expenses):
  total_expenses = sum(expenses)
  balance = income - total_expenses
  return total_expenses, balance


def main():
  print("=== ბიუჯეტის კალკულატორი ===")

  income = float(input("შეიყვანე თვიური შემოსავალი: "))
  expenses = []

  while True:
    raw = input("შეიყვანე ხარჯი (ან დააჭირე Enter-ს დასასრულებლად): ").strip()
    if raw == "":
      break

    try:
      amount = float(raw)
      if amount < 0:
        print("ხარჯი უარყოფითი ვერ იქნება, სცადე თავიდან.")
        continue
      expenses.append(amount)
    except ValueError:
      print("გთხოვ, შეიყვანე მხოლოდ რიცხვი.")

  total_expenses, balance = calculate_budget(income, expenses)

  print("\n--- შედეგი ---")
  print(f"შემოსავალი: {income:.2f}")
  print(f"ხარჯების რაოდენობა: {len(expenses)}")
  print(f"სულ ხარჯები: {total_expenses:.2f}")

  if balance > 0:
    print(f"ნაშთი (დანაზოგი): +{balance:.2f}")
  elif balance < 0:
    print(f"დეფიციტი (გადახარჯვა): {balance:.2f}")
  else:
    print("ბალანსი ნულზეა (0.00).")


if __name__ == "__main__":
  main()