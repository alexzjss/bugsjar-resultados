package saeg;

import br.usp.each.saeg.jaguar2.CoverageControllerLoader;
import br.usp.each.saeg.jaguar2.SpectrumExporterLoader;
import br.usp.each.saeg.jaguar2.core.Jaguar;
import br.usp.each.saeg.jaguar2.core.heuristic.Ochiai;
import br.usp.each.saeg.jaguar2.junit.JaguarJUnitRunListener;
import br.usp.each.saeg.jaguar2.spi.CoverageController;
import br.usp.each.saeg.jaguar2.spi.SpectrumExporter;

import java.io.IOException;

/**
 * Listener do Jaguar 2 que NAO zera a cobertura no testStarted; zera so depois de gravar o teste (testFinished).
 * Motivo (LOG4J2-104): o teste falha no construtor da classe de teste (campo TestLogger logger = (TestLogger) LogManager.getLogger(..)),
 * que o JUnit 4 executa ANTES de fireTestStarted. O listener original zera a cobertura no testStarted e perde as linhas do
 * LogManager exercitadas no construtor, e o CSV sai vazio. Aqui essa cobertura entra no teste que a causou.
 * Nao altera codigo de teste nem codigo do bug.
 */
public class JaguarSemResetListener extends JaguarJUnitRunListener {

    public JaguarSemResetListener() {
        this(new CoverageControllerLoader().load(), new SpectrumExporterLoader().load());
    }

    private JaguarSemResetListener(final CoverageController c, final SpectrumExporter e) {
        super(new Jaguar(c, e, new Ochiai(), Boolean.getBoolean("jaguar2.noDump")) {
            @Override
            public void testStarted() throws IOException {
                // nao zera
            }

            @Override
            public void testFinished(final boolean fail) {
                super.testFinished(fail);
                c.reset();
            }
        });
    }
}
