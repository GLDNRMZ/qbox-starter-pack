return {
    -- ===== randol_burgershot =====
    -- Job from Randolio/randol_burgershot's README, converted to Qbox format (numeric grade keys).
    ['burgershot'] = {
        label = 'Burgershot',
        defaultDuty = true,
        offDutyPay = false,
        grades = {
            [0] = { name = 'Trainee', payment = 50 },
            [1] = { name = 'Employee', payment = 75 },
            [2] = { name = 'Burger Flipper', payment = 100 },
            [3] = { name = 'Manager', payment = 125 },
            [4] = { name = 'Owner', isboss = true, bankAuth = true, payment = 150 },
        },
    },
}
