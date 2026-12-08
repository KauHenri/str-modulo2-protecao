namespace Pratica2
{
    partial class FormTelaPrincipal
    {
        /// <summary>
        /// Variável de designer necessária.
        /// </summary>
        private System.ComponentModel.IContainer components = null;

        /// <summary>
        /// Limpar os recursos que estão sendo usados.
        /// </summary>
        /// <param name="disposing">true se for necessário descartar os recursos gerenciados; caso contrário, false.</param>
        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        #region Código gerado pelo Windows Form Designer

        /// <summary>
        /// Método necessário para suporte ao Designer - não modifique 
        /// o conteúdo deste método com o editor de código.
        /// </summary>
        private void InitializeComponent()
        {
            this.components = new System.ComponentModel.Container();
            this.groupBox5 = new System.Windows.Forms.GroupBox();
            this.buttonPararMod2 = new System.Windows.Forms.Button();
            this.buttonIniciarMod2 = new System.Windows.Forms.Button();
            this.label7 = new System.Windows.Forms.Label();
            this.progressBarEnvioModulo2 = new System.Windows.Forms.ProgressBar();
            this.textBoxLong = new System.Windows.Forms.TextBox();
            this.textBoxLat = new System.Windows.Forms.TextBox();
            this.label8 = new System.Windows.Forms.Label();
            this.numericUpDownQtdePacotesMesmaArea = new System.Windows.Forms.NumericUpDown();
            this.label6 = new System.Windows.Forms.Label();
            this.label5 = new System.Windows.Forms.Label();
            this.label4 = new System.Windows.Forms.Label();
            this.numericUpDownQtdePacotes = new System.Windows.Forms.NumericUpDown();
            this.formsPlotDadosRecebidosModulo2 = new ScottPlot.FormsPlot();
            this.timerPlotaModulo2SinaisEnviados = new System.Windows.Forms.Timer(this.components);
            this.tableLayoutPanel1 = new System.Windows.Forms.TableLayoutPanel();
            this.groupBox1 = new System.Windows.Forms.GroupBox();
            this.groupBox5.SuspendLayout();
            ((System.ComponentModel.ISupportInitialize)(this.numericUpDownQtdePacotesMesmaArea)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.numericUpDownQtdePacotes)).BeginInit();
            this.tableLayoutPanel1.SuspendLayout();
            this.groupBox1.SuspendLayout();
            this.SuspendLayout();
            // 
            // groupBox5
            // 
            this.groupBox5.Controls.Add(this.buttonPararMod2);
            this.groupBox5.Controls.Add(this.buttonIniciarMod2);
            this.groupBox5.Controls.Add(this.label7);
            this.groupBox5.Controls.Add(this.progressBarEnvioModulo2);
            this.groupBox5.Controls.Add(this.textBoxLong);
            this.groupBox5.Controls.Add(this.textBoxLat);
            this.groupBox5.Controls.Add(this.label8);
            this.groupBox5.Controls.Add(this.numericUpDownQtdePacotesMesmaArea);
            this.groupBox5.Controls.Add(this.label6);
            this.groupBox5.Controls.Add(this.label5);
            this.groupBox5.Controls.Add(this.label4);
            this.groupBox5.Controls.Add(this.numericUpDownQtdePacotes);
            this.groupBox5.Dock = System.Windows.Forms.DockStyle.Fill;
            this.groupBox5.Location = new System.Drawing.Point(3, 3);
            this.groupBox5.Name = "groupBox5";
            this.groupBox5.Size = new System.Drawing.Size(344, 430);
            this.groupBox5.TabIndex = 48;
            this.groupBox5.TabStop = false;
            this.groupBox5.Text = "Config. pacotes para gerar";
            // 
            // buttonPararMod2
            // 
            this.buttonPararMod2.Enabled = false;
            this.buttonPararMod2.Location = new System.Drawing.Point(204, 340);
            this.buttonPararMod2.Name = "buttonPararMod2";
            this.buttonPararMod2.Size = new System.Drawing.Size(126, 36);
            this.buttonPararMod2.TabIndex = 69;
            this.buttonPararMod2.Text = "Parar";
            this.buttonPararMod2.UseVisualStyleBackColor = true;
            this.buttonPararMod2.Click += new System.EventHandler(this.buttonPararMod2_Click);
            // 
            // buttonIniciarMod2
            // 
            this.buttonIniciarMod2.Location = new System.Drawing.Point(15, 340);
            this.buttonIniciarMod2.Name = "buttonIniciarMod2";
            this.buttonIniciarMod2.Size = new System.Drawing.Size(129, 36);
            this.buttonIniciarMod2.TabIndex = 68;
            this.buttonIniciarMod2.Text = "Iniciar";
            this.buttonIniciarMod2.UseVisualStyleBackColor = true;
            this.buttonIniciarMod2.Click += new System.EventHandler(this.buttonIniciarMod2_Click);
            // 
            // label7
            // 
            this.label7.AutoSize = true;
            this.label7.Location = new System.Drawing.Point(12, 262);
            this.label7.Name = "label7";
            this.label7.Size = new System.Drawing.Size(191, 16);
            this.label7.TabIndex = 65;
            this.label7.Text = "Quantidade pacotes enviados:";
            // 
            // progressBarEnvioModulo2
            // 
            this.progressBarEnvioModulo2.Location = new System.Drawing.Point(15, 281);
            this.progressBarEnvioModulo2.Name = "progressBarEnvioModulo2";
            this.progressBarEnvioModulo2.Size = new System.Drawing.Size(315, 22);
            this.progressBarEnvioModulo2.TabIndex = 64;
            // 
            // textBoxLong
            // 
            this.textBoxLong.Location = new System.Drawing.Point(87, 205);
            this.textBoxLong.Name = "textBoxLong";
            this.textBoxLong.Size = new System.Drawing.Size(243, 22);
            this.textBoxLong.TabIndex = 63;
            this.textBoxLong.Text = "-48,259267";
            // 
            // textBoxLat
            // 
            this.textBoxLat.Location = new System.Drawing.Point(87, 171);
            this.textBoxLat.Name = "textBoxLat";
            this.textBoxLat.Size = new System.Drawing.Size(243, 22);
            this.textBoxLat.TabIndex = 62;
            this.textBoxLat.Text = "-18,919463";
            // 
            // label8
            // 
            this.label8.AutoSize = true;
            this.label8.Location = new System.Drawing.Point(15, 100);
            this.label8.Name = "label8";
            this.label8.Size = new System.Drawing.Size(211, 16);
            this.label8.TabIndex = 61;
            this.label8.Text = "Quantidade pacotes mesma área:";
            // 
            // numericUpDownQtdePacotesMesmaArea
            // 
            this.numericUpDownQtdePacotesMesmaArea.Location = new System.Drawing.Point(18, 119);
            this.numericUpDownQtdePacotesMesmaArea.Maximum = new decimal(new int[] {
            300000,
            0,
            0,
            0});
            this.numericUpDownQtdePacotesMesmaArea.Minimum = new decimal(new int[] {
            1,
            0,
            0,
            0});
            this.numericUpDownQtdePacotesMesmaArea.Name = "numericUpDownQtdePacotesMesmaArea";
            this.numericUpDownQtdePacotesMesmaArea.Size = new System.Drawing.Size(130, 22);
            this.numericUpDownQtdePacotesMesmaArea.TabIndex = 60;
            this.numericUpDownQtdePacotesMesmaArea.Value = new decimal(new int[] {
            300,
            0,
            0,
            0});
            // 
            // label6
            // 
            this.label6.AutoSize = true;
            this.label6.Location = new System.Drawing.Point(12, 208);
            this.label6.Name = "label6";
            this.label6.Size = new System.Drawing.Size(69, 16);
            this.label6.TabIndex = 58;
            this.label6.Text = "Longitude:";
            // 
            // label5
            // 
            this.label5.AutoSize = true;
            this.label5.Location = new System.Drawing.Point(12, 174);
            this.label5.Name = "label5";
            this.label5.Size = new System.Drawing.Size(57, 16);
            this.label5.TabIndex = 57;
            this.label5.Text = "Latitude:";
            // 
            // label4
            // 
            this.label4.AutoSize = true;
            this.label4.Location = new System.Drawing.Point(12, 39);
            this.label4.Name = "label4";
            this.label4.Size = new System.Drawing.Size(179, 16);
            this.label4.TabIndex = 56;
            this.label4.Text = "Quantidade total de pacotes:";
            // 
            // numericUpDownQtdePacotes
            // 
            this.numericUpDownQtdePacotes.Location = new System.Drawing.Point(18, 58);
            this.numericUpDownQtdePacotes.Maximum = new decimal(new int[] {
            300000,
            0,
            0,
            0});
            this.numericUpDownQtdePacotes.Minimum = new decimal(new int[] {
            1,
            0,
            0,
            0});
            this.numericUpDownQtdePacotes.Name = "numericUpDownQtdePacotes";
            this.numericUpDownQtdePacotes.Size = new System.Drawing.Size(130, 22);
            this.numericUpDownQtdePacotes.TabIndex = 55;
            this.numericUpDownQtdePacotes.Value = new decimal(new int[] {
            300000,
            0,
            0,
            0});
            // 
            // formsPlotDadosRecebidosModulo2
            // 
            this.formsPlotDadosRecebidosModulo2.Dock = System.Windows.Forms.DockStyle.Fill;
            this.formsPlotDadosRecebidosModulo2.Location = new System.Drawing.Point(3, 18);
            this.formsPlotDadosRecebidosModulo2.Margin = new System.Windows.Forms.Padding(5, 3, 5, 3);
            this.formsPlotDadosRecebidosModulo2.Name = "formsPlotDadosRecebidosModulo2";
            this.formsPlotDadosRecebidosModulo2.Size = new System.Drawing.Size(765, 409);
            this.formsPlotDadosRecebidosModulo2.TabIndex = 70;
            // 
            // timerPlotaModulo2SinaisEnviados
            // 
            this.timerPlotaModulo2SinaisEnviados.Interval = 1000;
            this.timerPlotaModulo2SinaisEnviados.Tick += new System.EventHandler(this.timerPlotaModulo2SinaisEnviados_Tick);
            // 
            // tableLayoutPanel1
            // 
            this.tableLayoutPanel1.ColumnCount = 2;
            this.tableLayoutPanel1.ColumnStyles.Add(new System.Windows.Forms.ColumnStyle(System.Windows.Forms.SizeType.Absolute, 350F));
            this.tableLayoutPanel1.ColumnStyles.Add(new System.Windows.Forms.ColumnStyle(System.Windows.Forms.SizeType.Percent, 100F));
            this.tableLayoutPanel1.Controls.Add(this.groupBox1, 1, 0);
            this.tableLayoutPanel1.Controls.Add(this.groupBox5, 0, 0);
            this.tableLayoutPanel1.Dock = System.Windows.Forms.DockStyle.Fill;
            this.tableLayoutPanel1.Location = new System.Drawing.Point(0, 0);
            this.tableLayoutPanel1.Name = "tableLayoutPanel1";
            this.tableLayoutPanel1.RowCount = 1;
            this.tableLayoutPanel1.RowStyles.Add(new System.Windows.Forms.RowStyle(System.Windows.Forms.SizeType.Percent, 100F));
            this.tableLayoutPanel1.Size = new System.Drawing.Size(1127, 436);
            this.tableLayoutPanel1.TabIndex = 49;
            // 
            // groupBox1
            // 
            this.groupBox1.Controls.Add(this.formsPlotDadosRecebidosModulo2);
            this.groupBox1.Dock = System.Windows.Forms.DockStyle.Fill;
            this.groupBox1.Location = new System.Drawing.Point(353, 3);
            this.groupBox1.Name = "groupBox1";
            this.groupBox1.Size = new System.Drawing.Size(771, 430);
            this.groupBox1.TabIndex = 0;
            this.groupBox1.TabStop = false;
            this.groupBox1.Text = "Visualização pacotes recebidos";
            // 
            // FormTelaPrincipal
            // 
            this.AutoScaleDimensions = new System.Drawing.SizeF(8F, 16F);
            this.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Font;
            this.ClientSize = new System.Drawing.Size(1127, 436);
            this.Controls.Add(this.tableLayoutPanel1);
            this.MaximizeBox = false;
            this.Name = "FormTelaPrincipal";
            this.StartPosition = System.Windows.Forms.FormStartPosition.CenterScreen;
            this.Text = "Gerador MockUP - módulo 5b";
            this.groupBox5.ResumeLayout(false);
            this.groupBox5.PerformLayout();
            ((System.ComponentModel.ISupportInitialize)(this.numericUpDownQtdePacotesMesmaArea)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.numericUpDownQtdePacotes)).EndInit();
            this.tableLayoutPanel1.ResumeLayout(false);
            this.groupBox1.ResumeLayout(false);
            this.ResumeLayout(false);

        }

        #endregion
        private System.Windows.Forms.GroupBox groupBox5;
        private System.Windows.Forms.Label label7;
        private System.Windows.Forms.ProgressBar progressBarEnvioModulo2;
        private System.Windows.Forms.TextBox textBoxLong;
        private System.Windows.Forms.TextBox textBoxLat;
        private System.Windows.Forms.Label label8;
        private System.Windows.Forms.NumericUpDown numericUpDownQtdePacotesMesmaArea;
        private System.Windows.Forms.Label label6;
        private System.Windows.Forms.Label label5;
        private System.Windows.Forms.Label label4;
        private System.Windows.Forms.NumericUpDown numericUpDownQtdePacotes;
        private ScottPlot.FormsPlot formsPlotDadosRecebidosModulo2;
        private System.Windows.Forms.Button buttonPararMod2;
        private System.Windows.Forms.Button buttonIniciarMod2;
        private System.Windows.Forms.Timer timerPlotaModulo2SinaisEnviados;
        private System.Windows.Forms.TableLayoutPanel tableLayoutPanel1;
        private System.Windows.Forms.GroupBox groupBox1;
    }
}

