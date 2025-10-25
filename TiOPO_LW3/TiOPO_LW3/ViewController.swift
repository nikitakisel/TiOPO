//
//  ViewController.swift
//  TiOPO_LW3
//
//  Created by Никита Киселев on 05.10.2025.
//

import Cocoa
import Foundation

// Вариант 13

class CartesianPlane13 {
    let R1: Double
    let R2: Double
    
    init(R1: Double, R2: Double) {
        self.R1 = R1
        self.R2 = R2
    }
    
    func testPoint(x: Double, y: Double) -> Int {
        let distance: Double = sqrt(x*x + y*y)
        if (x <= 0 && y >= 0 && distance <= R1) {
            return 1
        } else if (x >= 0 && y <= 0 && distance >= R1 && distance <= R2) {
            return 2
        }
        return 0
    }
}




class ViewController: NSViewController {

    override func viewDidLoad() {
        super.viewDidLoad()

        // Do any additional setup after loading the view.
    }

    override var representedObject: Any? {
        didSet {
        // Update the view, if already loaded.
        }
    }


}

