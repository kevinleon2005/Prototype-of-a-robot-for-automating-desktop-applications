from collections import OrderedDict

TESTS = OrderedDict({
    "Rol Administrador": OrderedDict({
        "Autenticación": [
            ("Iniciar Sesión OK",    "Tests.Tests.Login.LoginTest.login_ok_test"),
            ("Iniciar Sesión Error", "Tests.Tests.Login.LoginTest.login_error_test"),
        ],
        "Logs": OrderedDict({
            "Gestionar Logs": [
                ("Cargar Log OK", "Tests.Tests.Administrator.Logs.LogsTest.load_log_ok_test"),
                ("Cargar Log Error", "Tests.Tests.Administrator.Logs.LogsTest.load_log_error_test"),
                ("Anular Carga Log OK", "Tests.Tests.Administrator.Logs.LogsTest.anular_log_loaded_ok_test"),
            ],
            "Gestionar Escaneos": [
                ("Iniciar Escaneo Duplicados OK", "Tests.Tests.Administrator.Scans.ScansTest.scan_duplicate_codes_ok_test"),
                ("Detener Escaneo Duplicados OK", "Tests.Tests.Administrator.Scans.ScansTest.stop_scan_duplicate_codes_ok_test"),
            ],
            "Gestionar Reportes Paradas de Máquina": [
                ("Descargar Reporte Paradas de Máquina OK", "Tests.Tests.Administrator.StoppageReport.StoppageReportTest.download_report_machine_stoppages_ok_test"),
            ]
        }),
    }),
    "Rol Consultor": OrderedDict({
        "Autenticación": [
            ("Iniciar Sesión OK",    "Tests.Tests.Login.LoginTest.login_operator_ok_test"),
            ("Iniciar Sesión Error", "Tests.Tests.Login.LoginTest.login_operator_error_test"),
        ],
        "Logs": OrderedDict({
            "Gestionar Escaneos": [
                ("Iniciar Escaneo Duplicados OK", "Tests.Tests.Operator.Scans.ScansTest.scan_duplicate_codes_ok_test"),
                ("Detener Escaneo Duplicados OK", "Tests.Tests.Operator.Scans.ScansTest.stop_scan_duplicate_codes_ok_test"),
            ],
            "Gestionar Reportes Paradas de Máquina": [
                ("Descargar Reporte Paradas de Máquina OK", "Tests.Tests.Operator.StoppageReport.StoppageReportTest.download_report_machine_stoppages_ok_test"),
            ]
        }),
    }),
})