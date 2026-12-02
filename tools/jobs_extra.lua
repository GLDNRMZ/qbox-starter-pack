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
    -- ===== md-jobs =====
    -- Vanilla Unicorn has no job file in md-jobs; Tequi-la-la's is from items/Tequila la/jobdata.md (Qbox format).
    -- Hiring and pay are managed by the boss at the bar's tills (qbx_management).
    ['vu'] = {
        label = 'Vanilla Unicorn',
        type = 'restaurant',
        defaultDuty = true,
        offDutyPay = false,
        grades = {
            [0] = { name = 'Trainee', payment = 50 },
            [1] = { name = 'Bartender', payment = 75 },
            [2] = { name = 'Shift Lead', payment = 100 },
            [3] = { name = 'Manager', isboss = true, bankAuth = true, payment = 125 },
        },
    },
    ['tequilala'] = {
        label = 'Tequi-la-la',
        type = 'restaurant',
        defaultDuty = true,
        offDutyPay = false,
        grades = {
            [0] = { name = 'Recruit', payment = 50 },
            [1] = { name = 'Bartender', payment = 75 },
            [2] = { name = 'Shift Lead', payment = 100 },
            [3] = { name = 'Manager', isboss = true, bankAuth = true, payment = 125 },
        },
    },
}
