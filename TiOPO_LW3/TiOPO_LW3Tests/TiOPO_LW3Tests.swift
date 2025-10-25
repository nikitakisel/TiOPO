//
//  TiOPO_LW3Tests.swift
//  TiOPO_LW3Tests
//
//  Created by Никита Киселев on 05.10.2025.
//

import XCTest
@testable import TiOPO_LW3

final class CartesianPlaneTests: XCTestCase {
    var cartesianPlane: CartesianPlane13!
    var testData: [(x: Double, y: Double, result: Int)]!
    
    override func setUp() {
        super.setUp()
        cartesianPlane = CartesianPlane13(R1: 5, R2: 10)
        testData = []
    }
    
    override func tearDown() {
        cartesianPlane = nil
        testData = nil
        super.tearDown()
    }
    
    func testIsBelongToZoneByEquivalenceClasses() {
        testData.removeAll()
        testData = [
            // Классы эквивалентности
            (-3, 3, 1),             // Первая область
            (7, -3.5, 2),           // Вторая область
            
            (2, 1, 0),              // Вне области
            (-4, 4, 0),
            (-2, -2, 0),
            (2, -2, 0),
            (9.5, -5, 0),
        ]
        for item in testData {
            XCTAssertEqual(cartesianPlane.testPoint(x: item.x, y: item.y), item.result)
        }
    }
    
    func testIsBelongToZoneByBoundaryValues() {
        testData.removeAll()
        testData = [
            // Граничные значения
            (0, 0, 1),                                                               // 1
            (0, 4.999, 1), (0, 5, 1), (0, 5.001, 0),                                 // 2-4
            (-3, 4, 1),                                                              // 5
            (-4.999, 0, 1), (-5, 0, 1), (-5.001, 0, 0),                              // 6-8
            (0, -4.999, 0), (0, -5, 2), (0, -7.5, 2), (0, -10, 2), (0, -10.001, 0),  // 9-13
            (3, -4, 2), (8, -6, 2),                                                  // 14-15
            (4.999, 0, 0), (5, 0, 2), (7.5, 0, 2), (10, 0, 2), (10.001, 0, 0),       // 16-20
        ]
        for item in testData {
            XCTAssertEqual(cartesianPlane.testPoint(x: item.x, y: item.y), item.result)
        }
    }
}


//struct TiOPO_LW3Tests {
//
//    @Test func example() async throws {
//        // Write your test here and use APIs like `#expect(...)` to check expected conditions.
//    }
//
//}
