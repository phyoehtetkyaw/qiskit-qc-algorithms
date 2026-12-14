from quantum_lab.circuits.bell_state import BellState

def main():
  bs = BellState()

  b_00_c = bs.b00()
  b_00_res = bs.sampler(b_00_c, 100)
  print(b_00_c)
  print(b_00_res)

  b_10_c = bs.b10()
  b_10_res = bs.sampler(b_10_c, 100)
  print(b_10_c)
  print(b_10_res)

  b_01_c = bs.b01(measure=True)
  b_01_res = bs.sampler(b_01_c, 100)
  print(b_01_c)
  print(b_01_res)

  b_11_c = bs.b11(measure=True)
  b_11_res = bs.sampler(b_11_c, 100)
  print(b_11_c)
  print(b_11_res)


if __name__ == "__main__":
  main()