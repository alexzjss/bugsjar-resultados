package br.usp.each.saeg.jaguar2.bugsjar;

import br.usp.each.saeg.jaguar2.core.Jaguar;
import br.usp.each.saeg.jaguar2.junit.JaguarJUnitRunListener;
import java.lang.reflect.Field;
import org.junit.runner.Description;
import org.junit.runner.notification.Failure;

/**
 * Jaguar 2 (0.0.2) com falha em nível de CLASSE (@BeforeClass/@AfterClass): o JUnit notifica testFailure com Description
 * sem método e nenhum testStarted/testFinished acontece, então o JaguarJUnitRunListener original não salva cobertura
 * nenhuma e o jaguar2.csv sai vazio (ex.: ACCUMULO-1544, o @BeforeClass sobe o MiniAccumuloCluster e o código do patch roda aí).
 * Este listener estende o original sem mudar o algoritmo: zera a cobertura quando a classe começa (testRunStarted) e,
 * se uma falha de classe ocorre fora de qualquer teste, registra a classe como um teste que falhou (testFinished(true)).
 */
public class ClassFailJaguarListener extends JaguarJUnitRunListener {
    private final Jaguar jag;
    private boolean emTeste;

    public ClassFailJaguarListener() {
        super();
        try {
            Field f = JaguarJUnitRunListener.class.getDeclaredField("jaguar");
            f.setAccessible(true);
            jag = (Jaguar) f.get(this);
        } catch (Exception e) {
            throw new IllegalStateException(e);
        }
    }

    @Override
    public void testRunStarted(Description d) {
        super.testRunStarted(d);
        try {
            jag.testStarted(); // com jaguar2.noDump=true isto só zera a cobertura acumulada
        } catch (java.io.IOException e) {
            throw new IllegalStateException(e);
        }
    }

    @Override
    public void testStarted(Description d) throws java.io.IOException {
        emTeste = true;
        super.testStarted(d);
    }

    @Override
    public void testFinished(Description d) {
        super.testFinished(d);
        emTeste = false;
    }

    @Override
    public void testFailure(Failure f) {
        super.testFailure(f);
        if (!emTeste) {
            jag.testFinished(true);
        }
    }
}
