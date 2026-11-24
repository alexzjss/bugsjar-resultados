package br.usp.each.saeg.jaguar2.bugsjar;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.PrintStream;

import org.jacoco.core.analysis.Analyzer;
import org.jacoco.core.analysis.CoverageBuilder;
import org.jacoco.core.analysis.IClassCoverage;
import org.jacoco.core.analysis.ICounter;
import org.jacoco.core.data.ExecutionDataStore;
import org.junit.runner.Description;
import org.junit.runner.notification.Failure;
import org.junit.runner.notification.RunListener;

/**
 * Listener AUXILIAR da rodada Bugs.jar (não faz parte do Jaguar 2). A matriz do fork (target/coverageMatrix.txt) tem
 * uma linha por teste, sem nome de teste e sem cabeçalho das colunas. Este listener, usado ao lado do
 * JaguarJUnitRunListener, grava:
 *  - target/coverageMatrix.testes.txt: uma linha por linha da matriz, na mesma ordem: "P|F<TAB>nome do teste"
 *    (mesma regra do Jaguar: teste com assumption falha não entra);
 *  - target/coverageMatrix.colunas.txt: uma linha por coluna da matriz, "classe:linha", na ordem em que o
 *    JaCoCoController do fork percorre as classes (mesmo Analyzer/CoverageBuilder sobre jaguar2.classesDirs).
 */
public class MatrizListener extends RunListener {

    private boolean fail;
    private boolean skip;
    private boolean colunasGravadas;

    @Override
    public void testStarted(Description d) {
        fail = false;
        skip = false;
        if (!colunasGravadas) {
            colunasGravadas = true;
            try {
                colunas();
            } catch (Throwable t) {
                t.printStackTrace();
            }
        }
    }

    @Override
    public void testFailure(Failure f) {
        fail = true;
    }

    @Override
    public void testAssumptionFailure(Failure f) {
        skip = true;
    }

    @Override
    public void testFinished(Description d) {
        if (skip) {
            return;
        }
        try {
            PrintStream ps = new PrintStream(new FileOutputStream("target/coverageMatrix.testes.txt", true), false, "UTF-8");
            ps.println((fail ? "F" : "P") + "\t" + d.getDisplayName());
            ps.close();
        } catch (IOException e) {
            e.printStackTrace();
        }
    }

    private static void colunas() throws IOException {
        File dir = new File(System.getProperty("jaguar2.classesDirs", "target/classes")).getAbsoluteFile();
        if (!dir.isDirectory()) {
            return;
        }
        CoverageBuilder cb = new CoverageBuilder();
        new Analyzer(new ExecutionDataStore(), cb).analyzeAll(dir);
        PrintStream ps = new PrintStream(new FileOutputStream("target/coverageMatrix.colunas.txt"), false, "UTF-8");
        for (IClassCoverage cc : cb.getClasses()) {
            for (int i = cc.getFirstLine(); i <= cc.getLastLine(); i++) {
                if (cc.getLine(i).getStatus() == ICounter.EMPTY) {
                    continue;
                }
                ps.println(cc.getName() + ":" + i);
            }
        }
        ps.close();
    }
}
