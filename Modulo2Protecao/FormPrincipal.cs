using System;
using System.Drawing;
using System.IO;
using System.Windows.Forms;
using Modulo2Protecao.Configuracao;
using Modulo2Protecao.Protecao;
using Modulo2Protecao.Rede;
using Modulo2Protecao.Util;

namespace Modulo2Protecao
{
    /// <summary>
    /// Tela principal. Montada em código (sem arquivo .Designer) para ficar simples de ler.
    /// A tela só LÊ o estado das threads num timer; ela nunca participa do caminho do trip.
    /// </summary>
    public class FormPrincipal : Form
    {
        private ConfigMUs config;
        private ComunicacaoUdp rede;
        private GerenciadorMUs gerenciador;

        // Topo
        private readonly NumericUpDown numPorta = new NumericUpDown { Minimum = 1, Maximum = 65535, Width = 80 };
        private readonly Button btnIniciar = new Button { Text = "Iniciar", Width = 90 };
        private readonly Label lblStatus = new Label { AutoSize = true, Text = "Parado" };

        // MUs
        private readonly DataGridView grid = new DataGridView
        {
            Dock = DockStyle.Fill, ReadOnly = true, AllowUserToAddRows = false, AllowUserToDeleteRows = false,
            RowHeadersVisible = false, SelectionMode = DataGridViewSelectionMode.FullRowSelect,
            AutoSizeColumnsMode = DataGridViewAutoSizeColumnsMode.Fill
        };

        // Parâmetros (RF03)
        private readonly NumericUpDown numIdMU = new NumericUpDown { Minimum = 0, Maximum = 100000, Width = 80 };
        private readonly ComboBox cmbCurva = new ComboBox { DropDownStyle = ComboBoxStyle.DropDownList, Width = 160 };
        private readonly NumericUpDown numPickup51 = Num(0.1M, 100000M, 2);
        private readonly NumericUpDown numDial = Num(0.01M, 100M, 2);
        private readonly NumericUpDown numPickup50 = Num(0.1M, 100000M, 2);
        private readonly NumericUpDown numReset = Num(0M, 600000M, 0);
        private readonly Button btnSalvar = new Button { Text = "Salvar parâmetros da MU", Width = 180 };

        // Log
        private readonly ListBox lstLog = new ListBox { Dock = DockStyle.Fill, Font = new Font("Consolas", 9F), HorizontalScrollbar = true };

        private readonly Timer timerTela = new Timer { Interval = 250 };

        public FormPrincipal()
        {
            Text = "Módulo 2 – Proteção ANSI 50/51";
            Width = 1100; Height = 720;
            StartPosition = FormStartPosition.CenterScreen;

            string caminho = Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "config_mus.json");
            config = ConfigMUs.Carregar(caminho);
            numPorta.Value = config.porta;

            MontarTela();

            btnIniciar.Click += (s, e) => { if (rede == null) Iniciar(); else Parar(); };
            btnSalvar.Click += (s, e) => SalvarParametros();
            numIdMU.ValueChanged += (s, e) => CarregarParametros((int)numIdMU.Value);
            grid.SelectionChanged += (s, e) =>
            {
                if (grid.SelectedRows.Count == 1 && grid.SelectedRows[0].Cells[0].Value is int id)
                    numIdMU.Value = id;
            };
            timerTela.Tick += (s, e) => AtualizarTela();
            FormClosing += (s, e) => Parar();

            CarregarParametros(1);
            numIdMU.Value = 1;
            timerTela.Start();
        }

        private static NumericUpDown Num(decimal min, decimal max, int casas) =>
            new NumericUpDown { Minimum = min, Maximum = max, DecimalPlaces = casas, Width = 90, Increment = casas == 0 ? 100 : 0.1M };

        private void MontarTela()
        {
            var topo = new FlowLayoutPanel { Dock = DockStyle.Top, Height = 36, Padding = new Padding(6) };
            topo.Controls.Add(new Label { Text = "Porta UDP:", AutoSize = true, Padding = new Padding(0, 6, 0, 0) });
            topo.Controls.Add(numPorta);
            topo.Controls.Add(btnIniciar);
            topo.Controls.Add(new Label { Text = "   ", AutoSize = true });
            lblStatus.Padding = new Padding(0, 6, 0, 0);
            topo.Controls.Add(lblStatus);

            foreach (var nome in new[] { "idMU", "Estado", "Ia (A)", "Ib (A)", "Ic (A)", "F51 (%)", "Último pacote",
                                         "Pacotes", "Perdidos", "Latência trip (ms)" })
                grid.Columns.Add(nome, nome);

            cmbCurva.Items.AddRange(Enum.GetNames(typeof(TipoCurva)));
            var param = new FlowLayoutPanel { Dock = DockStyle.Fill, Padding = new Padding(6), FlowDirection = FlowDirection.TopDown, WrapContents = false };
            param.Controls.Add(Linha("idMU:", numIdMU));
            param.Controls.Add(Linha("Curva F51:", cmbCurva));
            param.Controls.Add(Linha("Pickup F51 (A):", numPickup51));
            param.Controls.Add(Linha("Dial (TD):", numDial));
            param.Controls.Add(Linha("Pickup F50 (A):", numPickup50));
            param.Controls.Add(Linha("Reset F51 (ms):", numReset));
            param.Controls.Add(btnSalvar);
            param.Controls.Add(new Label
            {
                AutoSize = true, MaximumSize = new Size(260, 0), ForeColor = Color.DimGray,
                Text = "MU sem parâmetros próprios usa o perfil padrão do config_mus.json. " +
                       "A mudança vale a partir do próximo pacote, sem reiniciar."
            });
            var grpParam = new GroupBox { Text = "Parâmetros de proteção", Dock = DockStyle.Right, Width = 290 };
            grpParam.Controls.Add(param);

            var grpMUs = new GroupBox { Text = "MUs conectadas", Dock = DockStyle.Fill };
            grpMUs.Controls.Add(grid);

            var cima = new Panel { Dock = DockStyle.Fill };
            cima.Controls.Add(grpMUs);
            cima.Controls.Add(grpParam);

            var grpLog = new GroupBox { Text = "Eventos", Dock = DockStyle.Fill };
            grpLog.Controls.Add(lstLog);

            var split = new SplitContainer { Dock = DockStyle.Fill, Orientation = Orientation.Horizontal, SplitterDistance = 380 };
            split.Panel1.Controls.Add(cima);
            split.Panel2.Controls.Add(grpLog);

            Controls.Add(split);
            Controls.Add(topo);
        }

        private static Control Linha(string rotulo, Control c)
        {
            var p = new FlowLayoutPanel { AutoSize = true, WrapContents = false, Margin = new Padding(0, 2, 0, 2) };
            p.Controls.Add(new Label { Text = rotulo, Width = 110, Padding = new Padding(0, 6, 0, 0) });
            p.Controls.Add(c);
            return p;
        }

        private void Iniciar()
        {
            try
            {
                rede = new ComunicacaoUdp((int)numPorta.Value, config.enderecoBroadcast);
                gerenciador = new GerenciadorMUs(config, rede);
                btnIniciar.Text = "Parar";
                numPorta.Enabled = false;
                Log.Info($"Escutando UDP broadcast na porta {rede.Porta}.");
                Log.Info($"Enviando broadcast para {rede.DescricaoDestino}.");
            }
            catch (Exception ex)
            {
                rede?.Dispose(); rede = null;
                MessageBox.Show("Não foi possível abrir a porta: " + ex.Message, Text);
            }
        }

        private void Parar()
        {
            if (rede == null) return;
            gerenciador?.Dispose(); gerenciador = null;
            rede.Dispose(); rede = null;
            btnIniciar.Text = "Iniciar";
            numPorta.Enabled = true;
            Log.Info("Recepção parada.");
        }

        private void CarregarParametros(int idMU)
        {
            ParametrosProtecao p = config.Obter(idMU);
            cmbCurva.SelectedItem = p.curva.ToString();
            numPickup51.Value = Limitar(numPickup51, p.pickup51);
            numDial.Value = Limitar(numDial, p.dial);
            numPickup50.Value = Limitar(numPickup50, p.pickup50);
            numReset.Value = Limitar(numReset, p.tempoResetMs);
        }

        private static decimal Limitar(NumericUpDown n, double v) =>
            Math.Min(n.Maximum, Math.Max(n.Minimum, (decimal)v));

        private void SalvarParametros()
        {
            if (numPickup50.Value <= numPickup51.Value)
            {
                MessageBox.Show("O pickup da F50 deve ser maior que o pickup da F51.", Text);
                return;
            }
            var p = new ParametrosProtecao
            {
                curva = (TipoCurva)Enum.Parse(typeof(TipoCurva), (string)cmbCurva.SelectedItem),
                pickup51 = (double)numPickup51.Value,
                dial = (double)numDial.Value,
                pickup50 = (double)numPickup50.Value,
                tempoResetMs = (double)numReset.Value
            };
            int id = (int)numIdMU.Value;
            config.Definir(id, p);
            Log.Info($"Parâmetros da MU {id} salvos: {p.curva}, Ip51={p.pickup51} A, TD={p.dial}, Ip50={p.pickup50} A.");
        }

        private void AtualizarTela()
        {
            int novas = 0;
            lstLog.BeginUpdate();
            while (novas < 200 && Log.TentarLer(out string linha))
            {
                lstLog.Items.Add(linha);
                novas++;
            }
            while (lstLog.Items.Count > 2000) lstLog.Items.RemoveAt(0);
            if (novas > 0) lstLog.TopIndex = lstLog.Items.Count - 1;
            lstLog.EndUpdate();

            if (gerenciador == null)
            {
                lblStatus.Text = "Parado";
                if (grid.Rows.Count > 0) grid.Rows.Clear();
                return;
            }

            var lista = gerenciador.Resumos();
            lblStatus.Text = $"MUs: {lista.Count}   JSON inválidos: {gerenciador.Invalidos}   Pacotes de outros módulos: {gerenciador.Ignorados}";

            double agora = Relogio.AgoraMs;
            while (grid.Rows.Count > lista.Count) grid.Rows.RemoveAt(grid.Rows.Count - 1);
            while (grid.Rows.Count < lista.Count) grid.Rows.Add();
            for (int i = 0; i < lista.Count; i++)
            {
                ResumoMU r = lista[i];
                var row = grid.Rows[i];
                row.SetValues(r.idMU, r.estado.ToString(), r.Ia.ToString("F2"), r.Ib.ToString("F2"), r.Ic.ToString("F2"),
                    (r.acumulador * 100).ToString("F0"), $"{r.ultimaUri} há {(agora - r.ultimoPacoteMs):F0} ms",
                    r.pacotes, r.perdidos, r.ultimaLatenciaTripMs > 0 ? r.ultimaLatenciaTripMs.ToString("F3") : "-");
                row.DefaultCellStyle.BackColor =
                    r.estado == EstadoProtecao.Trip ? Color.MistyRose :
                    r.estado == EstadoProtecao.Pickup ? Color.LightYellow : Color.White;
            }
        }
    }
}
