//
//  task1.swift
//  TiOPO_LW2
//
//  Created by Никита Киселев on 06.10.2025.
//

import Foundation

// Задание 1
class Integrator {
    let tolerance: Double = 1e-14
    
    func integrate(a: Double, b: Double, f: (Double) -> Double, FN: Int, LN: Int) -> Double {
        guard a != b else { return 0.0 }

        var n = 10 // Initial number of subintervals
        var In: Double = 0.0
        var I2n: Double = 0.0

        func calculateIntegral(n: Int) -> Double {
            let h = (b - a) / Double(n)
            var sum: Double = 0.0
            for i in 1...n {
                let xi = a + (Double(i) - 0.5) * h
                sum += f(xi)
                assert(xi >= a && xi <= b, "Выход за границы диапазона интегрирования!")
            }
            return h * sum
        }

        In = calculateIntegral(n: n)
        n *= 2
        I2n = calculateIntegral(n: n)
        
        var delta: Double = 0.0
        var step: Int = 0
        var h: Double

        while abs(I2n - In) / 3.0 > tolerance {
            In = I2n
            n *= 2
            I2n = calculateIntegral(n: n)
            
            step += 1
            h = Double(b - a) / Double(n);
            delta = abs(I2n - In) / 3.0
            
            NSLog("Шаг \(step): n = \(n), h = \(h), integral_n = \(In), integral_2n = \(I2n), delta = \(delta)")
            
            if (step == FN) {
                debugPrint("FN шаг \(FN): Интеграл = \(In)");

            }
                
            if (step == LN) {
                NSLog("LN шаг \(LN): Интеграл = \(In)");
            }
        }
        
        print("Погрешность: \(delta)")
        return I2n
    }
}

func function13(x: Double) -> Double {
    return pow(x, 2) + sin(0.48 * (x + 2)) / pow(2.718, pow(x, 2) + 0.38)
}
