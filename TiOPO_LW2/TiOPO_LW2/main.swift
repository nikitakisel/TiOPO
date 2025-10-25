//
//  main.swift
//  TiOPO_LW2
//
//  Created by Никита Киселев on 06.10.2025.
//

import Foundation

func main() {
    NSLog("Начало трассировки")

    let integrator = Integrator()
    let integralValue1 = integrator.integrate(a: 0.4, b: 1.0, f: function13, FN: 15, LN: 12)
    NSLog("Интеграл f(x) | a, b = \(integralValue1)")

    let sumOfAriphmeticalProgression = ArithmeticProgression.findSumOfArithmeticProgression(a0: 10, d: 3, n: 10)
    NSLog("Сумма арифм. прогрессии = \(sumOfAriphmeticalProgression)")

    NSLog("Конец трассировки")
}

main()
