from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler
from qiskit_aer import AerSimulator

class BellState:
  def b00(__self):
    qc = QuantumCircuit(2, 2)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])

    return qc


  def b10(__self):
    qc = QuantumCircuit(2, 2)
    qc.x(0)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])

    return qc


  def b01(__self):
    qc = QuantumCircuit(2, 2)
    qc.x(1)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])

    return qc


  def b11(__self):
    qc = QuantumCircuit(2, 2)
    qc.x(0)
    qc.x(1)
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])

    return qc
  

  def sampler(__self, qc, shots: int = 100):
    sampler = StatevectorSampler()
    res = sampler.run([qc], shots=shots).result()

    return res[0].data.c.get_counts()


  def aer(__self, qc, shots: int = 100):
    res = AerSimulator().run(qc, shots=shots).result()

    return res.get_counts()
