// program.cs
using System;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Text.Json;
using System.Threading.Tasks;
using FastReport;
using FastReport.Export.OoXML;

public class TestCaseReport
{
    public string TestName { get; set; } = "";
    public string Url { get; set; } = "";
    public string HttpMethod { get; set; } = "";
    public object? Input { get; set; }
    public int StatusCode { get; set; }
    public object? Output { get; set; }
    public bool AllAssertionsPassed { get; set; }
    public string Description { get; set; } = "";
    public string BeforeImagePath { get; set; } = "";
    public string AfterImagePath { get; set; } = "";
    // Bytes PNG en memoria: FastReport los incrusta directamente sin re-renderizar ni re-codificar
    [System.Text.Json.Serialization.JsonIgnore]
    public byte[]? BeforeImageBytes { get; set; }
    [System.Text.Json.Serialization.JsonIgnore]
    public byte[]? AfterImageBytes { get; set; }
}

public class ReportPayload
{
    public string System { get; set; } = "Sistema Chance";
    public string Environment { get; set; } = "Pruebas";
    public string Ticket { get; set; } = "No aplica";
    public string Attempt { get; set; } = "1";
    public string Tester { get; set; } = "";
    public string Applicant { get; set; } = "";
    public List<TestCaseReport> Data { get; set; } = new();
}

public static class Program
{
    public static async Task<int> Main(string[] args)
    {
        if (args.Length < 3) { Console.Error.WriteLine("Faltan argumentos."); return 1; }
        var frxPath = Path.GetFullPath(args[0]);
        var jsonPath = Path.GetFullPath(args[1]);
        var outPath = Path.GetFullPath(args[2]);

        if (!File.Exists(frxPath)) { Console.Error.WriteLine("No existe FRX."); return 2; }
        if (!File.Exists(jsonPath)) { Console.Error.WriteLine("No existe JSON."); return 3; }

        var docxPath = Path.ChangeExtension(outPath, ".docx");
        Directory.CreateDirectory(Path.GetDirectoryName(docxPath)!);

        var json = await File.ReadAllTextAsync(jsonPath);
        var payload = JsonSerializer.Deserialize<ReportPayload>(
            json, new JsonSerializerOptions { PropertyNameCaseInsensitive = true }
        ) ?? new ReportPayload();

        if (payload.Data == null || payload.Data.Count == 0)
        {
            Console.Error.WriteLine("payload.Data está vacío (0 filas).");
            return 4;
        }

        // Normaliza rutas y carga bytes PNG nativos (evita re-renderizado a 96 DPI en el export)
        foreach (var row in payload.Data)
        {
            if (!string.IsNullOrWhiteSpace(row.BeforeImagePath))
            {
                try
                {
                    row.BeforeImagePath = Path.GetFullPath(row.BeforeImagePath);
                    if (File.Exists(row.BeforeImagePath))
                        row.BeforeImageBytes = File.ReadAllBytes(row.BeforeImagePath);
                    else
                        Console.Error.WriteLine($"WARN: BeforeImagePath no existe: {row.BeforeImagePath}");
                }
                catch (Exception ex)
                {
                    Console.Error.WriteLine($"WARN: BeforeImagePath inválido ({row.BeforeImagePath}): {ex.Message}");
                }
            }
            if (!string.IsNullOrWhiteSpace(row.AfterImagePath))
            {
                try
                {
                    row.AfterImagePath = Path.GetFullPath(row.AfterImagePath);
                    if (File.Exists(row.AfterImagePath))
                        row.AfterImageBytes = File.ReadAllBytes(row.AfterImagePath);
                    else
                        Console.Error.WriteLine($"WARN: AfterImagePath no existe: {row.AfterImagePath}");
                }
                catch (Exception ex)
                {
                    Console.Error.WriteLine($"WARN: AfterImagePath inválido ({row.AfterImagePath}): {ex.Message}");
                }
            }
        }

        using var report = new Report();
        report.Load(frxPath);

        // Parámetros
        report.SetParameterValue("System", payload.System);
        report.SetParameterValue("Environment", payload.Environment);
        report.SetParameterValue("Ticket", payload.Ticket);
        report.SetParameterValue("Attempt", payload.Attempt);
        report.SetParameterValue("Tester", payload.Tester);
        report.SetParameterValue("Applicant", payload.Applicant);

        // Datos
        report.RegisterData(payload.Data, "TestCaseReport");
        var ds = report.GetDataSource("TestCaseReport");
        if (ds != null) ds.Enabled = true;

        report.Prepare();

        using (var word = new Word2007Export())
        {
            word.Wysiwyg = true;
            word.ImagesOriginalResolution = true;
            word.JpegCompression = false;
            word.JpegQuality = 100;
            word.PrintOptimized = true;
            report.Export(word, docxPath);
        }

        Console.WriteLine($"DOCX generado: {docxPath}");
        return 0;
    }
}