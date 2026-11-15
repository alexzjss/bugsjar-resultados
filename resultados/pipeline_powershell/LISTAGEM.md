# Listagem por bug (Maven x Jaguar x patch do repositorio)

Gerado em 2026-10-29T16:36:49. Total de bugs executados: 122.

## Resumo por projeto

| Projeto | Bugs | Maven compilou/testou | Jaguar gerou ranking |
|---|---|---|---|
| camel | 21 | 0 | 0 |
| commons-math | 59 | 58 | 57 |
| logging-log4j2 | 21 | 8 | 0 |
| wicket | 21 | 0 | 0 |

## commons-math: detalhe por bug

### MATH-1005_91d280b7

- **Maven:** BUILD FAILURE | Tests run: 0, Failures: 0, Errors: 0, Skipped: 0 | repo: Tests run: 5035, Failures: 0, Errors: 1, Skipped: 49
- **Testes que falharam no Maven:** fraction.BigFractionTest#testDigitLimitConstructor; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** util/MathArrays.java | linhas: 818-824
- **Jaguar:** FALHOU (exit )

### MATH-1005_91d280b7

- **Maven:** BUILD SUCCESS | Tests run: 5035, Failures: 1, Errors: 1, Skipped: 49 | repo: Tests run: 5035, Failures: 0, Errors: 1, Skipped: 49
- **Testes que falharam no Maven:** util.FastMathTest#checkMissingFastMathClasses; util.MathArraysTest#testLinearCombinationWithSingleElementArray
- **Patch do desenvolvedor (causa do bug):** util/MathArrays.java | linhas: 818-824
- **Jaguar:** 

### MATH-1045_a4ffd393

- **Maven:** BUILD SUCCESS | Tests run: 5392, Failures: 2, Errors: 0, Skipped: 49 | repo: Tests run: 5392, Failures: 1, Errors: 0, Skipped: 49
- **Testes que falharam no Maven:** linear.EigenSolverTest#testNonInvertibleMath1045; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** linear/EigenDecomposition.java | linhas: 513-522, 523-529
- **Jaguar (Tarantula) top 3 linhas:** linear.EigenDecomposition.842 (1,00); linear.EigenDecomposition.849 (1,00); linear.EigenDecomposition.821 (1,00)
- **Jaguar x patch:** nenhuma linha do patch ranqueada

### MATH-1045_c979a6f0

- **Maven:** BUILD SUCCESS | Tests run: 5393, Failures: 2, Errors: 0, Skipped: 49 | repo: Tests run: 5393, Failures: 1, Errors: 0, Skipped: 49
- **Testes que falharam no Maven:** linear.EigenSolverTest#testIsNonSingularTinyOutOfOrderEigenvalue; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** linear/EigenDecomposition.java | linhas: 513-521
- **Jaguar (Tarantula) top 3 linhas:** linear.EigenDecomposition.858 (1,00); linear.EigenDecomposition.866 (1,00); linear.EigenDecomposition.837 (1,00)
- **Jaguar x patch:** nenhuma linha do patch ranqueada

### MATH-1051_bda25b40

- **Maven:** BUILD SUCCESS | Tests run: 5400, Failures: 2, Errors: 0, Skipped: 49 | repo: Tests run: 5400, Failures: 1, Errors: 0, Skipped: 49
- **Testes que falharam no Maven:** linear.EigenDecompositionTest#testMath1051; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** linear/SchurTransformer.java | linhas: 364-378
- **Jaguar (Tarantula) top 3 linhas:** linear.SchurTransformer.206 (1,00); linear.SchurTransformer.207 (1,00); linear.SchurTransformer.290 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 16 de 39632 (empatadas no mesmo score: 16)

### MATH-1058_4ebd967c

- **Maven:** BUILD SUCCESS | Tests run: 5428, Failures: 4, Errors: 0, Skipped: 49 | repo: Tests run: 5428, Failures: 3, Errors: 0, Skipped: 49
- **Testes que falharam no Maven:** distribution.LogNormalDistributionTest#testTinyVariance; distribution.WeibullDistributionTest#testInverseCumulativeProbabilitySmallPAccuracy; special.BetaTest#testRegularizedBetaTinyArgument; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** distribution/LogNormalDistribution.java, distribution/WeibullDistribution.java, special/Beta.java | linhas: 289-296, 221-228, 218-225
- **Jaguar (Tarantula) top 3 linhas:** distribution.LogNormalDistribution.67 (1,00); distribution.LogNormalDistribution.64 (1,00); distribution.LogNormalDistribution.292 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 3 de 39713 (empatadas no mesmo score: 5)

### MATH-1065_996c0c16

- **Maven:** BUILD SUCCESS | Tests run: 5714, Failures: 3, Errors: 0, Skipped: 51 | repo: Tests run: 5714, Failures: 1, Errors: 0, Skipped: 51
- **Testes que falharam no Maven:** distribution.EnumeratedRealDistributionTest#testIssue1065; ml.neuralnet.NetworkTest#testIterationOrder; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** distribution/EnumeratedRealDistribution.java | linhas: 18-29, 138-144
- **Jaguar (Tarantula) top 3 linhas:** distribution.EnumeratedRealDistribution.179 (1,00); distribution.EnumeratedRealDistribution.180 (1,00); distribution.EnumeratedRealDistribution.200 (1,00)
- **Jaguar x patch:** nenhuma linha do patch ranqueada

### MATH-1067_aff82362

- **Maven:** BUILD SUCCESS | Tests run: 5476, Failures: 2, Errors: 0, Skipped: 51 | repo: Tests run: 5476, Failures: 1, Errors: 0, Skipped: 51
- **Testes que falharam no Maven:** ml.neuralnet.NetworkTest#testIterationOrder; special.BetaTest#testMath1067; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** special/Beta.java | linhas: 189-200
- **Jaguar (Tarantula) top 3 linhas:** random.MersenneTwister.133 (1,00); random.MersenneTwister.134 (1,00); random.MersenneTwister.131 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 34 de 39777 (empatadas no mesmo score: 34)

### MATH-1068_b12610d3

- **Maven:** BUILD SUCCESS | Tests run: 5477, Failures: 2, Errors: 0, Skipped: 51 | repo: Tests run: 5477, Failures: 1, Errors: 0, Skipped: 51
- **Testes que falharam no Maven:** ml.neuralnet.NetworkTest#testIterationOrder; stat.correlation.KendallsCorrelationTest#testLargeArray; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** stat/correlation/KendallsCorrelation.java | linhas: 160-167, 254-261
- **Jaguar (Tarantula) top 3 linhas:** stat.correlation.KendallsCorrelation.188 (1,00); stat.correlation.KendallsCorrelation.248 (1,00); stat.correlation.KendallsCorrelation.186 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 46 de 39777 (empatadas no mesmo score: 64)

### MATH-1070_8e5867ed

- **Maven:** BUILD SUCCESS | Tests run: 5472, Failures: 2, Errors: 0, Skipped: 51 | repo: Tests run: 5472, Failures: 1, Errors: 0, Skipped: 51
- **Testes que falharam no Maven:** ml.neuralnet.NetworkTest#testIterationOrder; util.FastMathTest#checkMissingFastMathClasses; util.PrecisionTest#testRoundFloat
- **Patch do desenvolvedor (causa do bug):** util/Precision.java | linhas: 491-499, 516-523
- **Jaguar (Tarantula) top 3 linhas:** util.Precision.501 (1,00); util.Precision.504 (1,00); util.Precision.498 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 3 de 39780 (empatadas no mesmo score: 52)

### MATH-1080_b285f170

- **Maven:** BUILD SUCCESS | Tests run: 5478, Failures: 2, Errors: 0, Skipped: 51 | repo: Tests run: 5478, Failures: 1, Errors: 0, Skipped: 51
- **Testes que falharam no Maven:** ml.neuralnet.NetworkTest#testIterationOrder; optim.linear.SimplexSolverTest#testSolutionCallback; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** optim/linear/LinearConstraintSet.java | linhas: 16-26, 30-38
- **Jaguar (Tarantula) top 3 linhas:** optim.nonlinear.scalar.GoalType.30 (1,00); optim.nonlinear.scalar.GoalType.32 (1,00); optim.linear.Relationship.27 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 205 de 39799 (empatadas no mesmo score: 237)

### MATH-1088_63d88c74

- **Maven:** BUILD SUCCESS | Tests run: 5605, Failures: 3, Errors: 0, Skipped: 51 | repo: Tests run: 5605, Failures: 1, Errors: 0, Skipped: 51
- **Testes que falharam no Maven:** ml.neuralnet.NetworkTest#testIterationOrder; util.FastMathTest#checkMissingFastMathClasses; util.MultidimensionalCounterTest#testIteratorNoMoreElements
- **Patch do desenvolvedor (causa do bug):** util/MultidimensionalCounter.java | linhas: 17-23, 77-83, 90-109
- **Jaguar (Tarantula) top 3 linhas:** util.MultidimensionalCounter$Iterator.93 (1,00); util.MultidimensionalCounter$Iterator.115 (1,00); util.MultidimensionalCounter$Iterator.94 (1,00)
- **Jaguar x patch:** nenhuma linha do patch ranqueada

### MATH-1089_e91d0f05

- **Maven:** BUILD SUCCESS | Tests run: 5603, Failures: 3, Errors: 0, Skipped: 51 | repo: Tests run: 5603, Failures: 1, Errors: 0, Skipped: 51
- **Testes que falharam no Maven:** ml.neuralnet.NetworkTest#testIterationOrder; util.FastMathTest#checkMissingFastMathClasses; util.PrecisionTest#testRoundDouble
- **Patch do desenvolvedor (causa do bug):** util/Precision.java | linhas: 392-402
- **Jaguar (Tarantula) top 3 linhas:** util.Precision.399 (1,00); util.Precision.400 (1,00); util.Precision.397 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 40997 (empatadas no mesmo score: 9)

### MATH-1093_7cfbc0da

- **Maven:** BUILD SUCCESS | Tests run: 5627, Failures: 3, Errors: 0, Skipped: 51 | repo: Tests run: 5627, Failures: 1, Errors: 0, Skipped: 51
- **Testes que falharam no Maven:** geometry.spherical.oned.ArcsSetTest#testSplitWithinEpsilon; ml.neuralnet.NetworkTest#testIterationOrder; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** geometry/spherical/oned/ArcsSet.java | linhas: 717-727, 749-759, 763-814, 822-852
- **Jaguar (Tarantula) top 3 linhas:** ml.neuralnet.Network.141 (1,00); geometry.spherical.oned.ArcsSet.830 (1,00); geometry.spherical.oned.ArcsSet.806 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 2 de 41197 (empatadas no mesmo score: 3)

### MATH-1096_19c1c3bb

- **Maven:** BUILD SUCCESS | Tests run: 5671, Failures: 3, Errors: 1, Skipped: 51 | repo: Tests run: 5671, Failures: 1, Errors: 1, Skipped: 51
- **Testes que falharam no Maven:** geometry.enclosing.WelzlEncloser3DTest#testReducingBall; geometry.euclidean.threed.SphereGeneratorTest#testDegeneratedCase; ml.neuralnet.NetworkTest#testIterationOrder; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** geometry/enclosing/WelzlEncloser.java, geometry/euclidean/threed/SphereGenerator.java, geometry/euclidean/twod/DiskGenerator.java | linhas: 89-95, 100-107, 19-31, 88-112, 114-155, 18-27, 66-108
- **Jaguar (Tarantula) top 3 linhas:** exception.MathInternalError.38 (1,00); exception.MathInternalError.39 (1,00); geometry.enclosing.WelzlEncloser.104 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 3 de 41554 (empatadas no mesmo score: 4)

### MATH-1096_faf99727

- **Maven:** BUILD SUCCESS | Tests run: 5656, Failures: 3, Errors: 2, Skipped: 54 | repo: Tests run: 5656, Failures: 0, Errors: 2, Skipped: 54
- **Testes que falharam no Maven:** geometry.enclosing.WelzlEncloser2DTest#testLargeSamples; geometry.enclosing.WelzlEncloser2DTest#testReducingBall1; geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.neuralnet.NetworkTest#testIterationOrder; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** geometry/enclosing/Encloser.java, geometry/enclosing/WelzlEncloser.java | linhas: 16-24, 34-40, 65-74, 81-95, 103-110, 122-150, 162-169
- **Jaguar (Tarantula) top 3 linhas:** geometry.euclidean.twod.Vector2DFormat.126 (1,00); geometry.euclidean.twod.Vector2DFormat.136 (1,00); geometry.euclidean.twod.Vector2DFormat.132 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 13 de 41461 (empatadas no mesmo score: 21)

### MATH-1103_a6f96306

- **Maven:** BUILD SUCCESS | Tests run: 5909, Failures: 7, Errors: 0, Skipped: 37 | repo: Tests run: 5909, Failures: 5, Errors: 0, Skipped: 37
- **Testes que falharam no Maven:** fitting.leastsquares.EvaluationTest#testEvaluateCopiesPoint; fitting.leastsquares.GaussNewtonOptimizerWithCholeskyTest#testPointCopy; fitting.leastsquares.GaussNewtonOptimizerWithLUTest#testPointCopy; fitting.leastsquares.GaussNewtonOptimizerWithQRTest#testPointCopy; fitting.leastsquares.LevenbergMarquardtOptimizerTest#testPointCopy; geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.neuralnet.NetworkTest#testIterationOrder; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** fitting/leastsquares/GaussNewtonOptimizer.java, fitting/leastsquares/LeastSquaresFactory.java, fitting/leastsquares/LevenbergMarquardtOptimizer.java | linhas: 197-206, 227-236, 332-339, 328-335, 445-452
- **Jaguar (Tarantula) top 3 linhas:** linear.ArrayRealVector.732 (1,00); ml.neuralnet.Network.142 (0,99); linear.RealVectorFormat.203 (0,99)
- **Jaguar x patch:** 1a linha do patch na posicao 64 de 42027 (empatadas no mesmo score: 67)

### MATH-1106_e2dc384d

- **Maven:** BUILD SUCCESS | Tests run: 5905, Failures: 3, Errors: 0, Skipped: 37 | repo: Tests run: 5905, Failures: 1, Errors: 0, Skipped: 37
- **Testes que falharam no Maven:** fitting.leastsquares.LevenbergMarquardtOptimizerTest#testEvaluationCount; geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.neuralnet.NetworkTest#testIterationOrder; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** fitting/leastsquares/LevenbergMarquardtOptimizer.java | linhas: 506-513, 527-534
- **Jaguar (Tarantula) top 3 linhas:** fitting.leastsquares.OptimumImpl.61 (1,00); ml.neuralnet.Network.142 (1,00); ml.neuralnet.twod.NeuronSquareMesh2D.339 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 7 de 42024 (empatadas no mesmo score: 7)

### MATH-1115_2a6c6409

- **Maven:** BUILD SUCCESS | Tests run: 5960, Failures: 2, Errors: 1, Skipped: 37 | repo: Tests run: 5960, Failures: 0, Errors: 1, Skipped: 37
- **Testes que falharam no Maven:** geometry.euclidean.threed.PolyhedronsSetTest#testTooThinBox; geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.neuralnet.NetworkTest#testIterationOrder; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** geometry/euclidean/threed/PolyhedronsSet.java | linhas: 59-65, 190-196
- **Jaguar (Tarantula) top 3 linhas:** geometry.partitioning.utilities.OrderedTuple.256 (1,00); geometry.partitioning.utilities.OrderedTuple.142 (1,00); geometry.partitioning.utilities.OrderedTuple.141 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 19 de 42182 (empatadas no mesmo score: 25)

### MATH-1117_f4c926ea

- **Maven:** BUILD SUCCESS | Tests run: 5958, Failures: 2, Errors: 1, Skipped: 37 | repo: Tests run: 5958, Failures: 0, Errors: 1, Skipped: 37
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; geometry.euclidean.twod.PolygonsSetTest#testTooThinBox; ml.neuralnet.NetworkTest#testIterationOrder; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** geometry/euclidean/twod/PolygonsSet.java | linhas: 64-70, 219-225
- **Jaguar (Tarantula) top 3 linhas:** geometry.euclidean.twod.Line.175 (1,00); geometry.euclidean.twod.Line.172 (1,00); geometry.euclidean.twod.Line.173 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 14 de 42177 (empatadas no mesmo score: 21)

### MATH-1121_5a6ccd58

- **Maven:** BUILD SUCCESS | Tests run: 5962, Failures: 2, Errors: 0, Skipped: 37 | repo: Tests run: 5962, Failures: 1, Errors: 0, Skipped: 37
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; optim.univariate.BrentOptimizerTest#testQuinticMinStatistics; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** optim/univariate/BrentOptimizer.java | linhas: 150-157, 238-245, 281-288
- **Jaguar (Tarantula) top 3 linhas:** stat.descriptive.rank.Percentile.383 (1,00); stat.descriptive.rank.Percentile.384 (1,00); stat.descriptive.rank.Percentile.428 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 148 de 42194 (empatadas no mesmo score: 190)

### MATH-1123_a197ba85

- **Maven:** BUILD SUCCESS | Tests run: 5964, Failures: 1, Errors: 2, Skipped: 37 | repo: Tests run: 5964, Failures: 0, Errors: 2, Skipped: 37
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.AklToussaintHeuristicTest#testIssue1123; geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; geometry.euclidean.twod.hull.MonotoneChainTest#testIssue1123; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** geometry/partitioning/BSPTree.java | linhas: 294-301
- **Jaguar (Tarantula) top 3 linhas:** geometry.euclidean.twod.hull.MonotoneChain.74 (1,00); geometry.euclidean.twod.hull.MonotoneChain.73 (1,00); geometry.euclidean.twod.hull.MonotoneChain.158 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 207 de 42193 (empatadas no mesmo score: 210)

### MATH-1127_ba62c59d

- **Maven:** BUILD SUCCESS | Tests run: 5966, Failures: 2, Errors: 0, Skipped: 37 | repo: Tests run: 5966, Failures: 1, Errors: 0, Skipped: 37
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; util.FastMathTest#checkMissingFastMathClasses; util.PrecisionTest#testMath1127
- **Patch do desenvolvedor (causa do bug):** util/Precision.java | linhas: 62-68, 109-116, 190-197, 201-222, 315-327, 329-350
- **Jaguar (Tarantula) top 3 linhas:** random.MersenneTwister.133 (1,00); random.MersenneTwister.134 (1,00); random.MersenneTwister.131 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 5 de 42203 (empatadas no mesmo score: 5)

### MATH-1129_d4f978dd

- **Maven:** BUILD SUCCESS | Tests run: 5968, Failures: 3, Errors: 0, Skipped: 37 | repo: Tests run: 5968, Failures: 2, Errors: 0, Skipped: 37
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; stat.descriptive.DescriptiveStatisticsTest#testMath1129; stat.descriptive.SynchronizedDescriptiveStatisticsTest#testMath1129; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** stat/descriptive/rank/Percentile.java | linhas: 440-452
- **Jaguar (Tarantula) top 3 linhas:** stat.descriptive.DescriptiveStatistics.140 (1,00); stat.descriptive.DescriptiveStatistics.139 (1,00); stat.descriptive.DescriptiveStatistics.143 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 100 de 42223 (empatadas no mesmo score: 101)

### MATH-1135_a7363a2a

- **Maven:** BUILD SUCCESS | Tests run: 6075, Failures: 1, Errors: 2, Skipped: 37 | repo: Tests run: 6075, Failures: 0, Errors: 2, Skipped: 37
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.AklToussaintHeuristicTest#testCollinearPointOnExistingBoundary; geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; geometry.euclidean.twod.hull.MonotoneChainTest#testCollinearPointOnExistingBoundary; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** geometry/euclidean/twod/hull/MonotoneChain.java | linhas: 160-168
- **Jaguar (Tarantula) top 3 linhas:** geometry.euclidean.twod.hull.ConvexHull2D.98 (1,00); geometry.euclidean.twod.hull.ConvexHull2D.67 (1,00); geometry.euclidean.twod.hull.AbstractConvexHullGenerator2D.106 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 7 de 42642 (empatadas no mesmo score: 9)

### MATH-1136_cc4ab51e

- **Maven:** BUILD SUCCESS | Tests run: 6076, Failures: 2, Errors: 0, Skipped: 37 | repo: Tests run: 6076, Failures: 1, Errors: 0, Skipped: 37
- **Testes que falharam no Maven:** distribution.BinomialDistributionTest#testDegenerate2; geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** distribution/BinomialDistribution.java | linhas: 106-112
- **Jaguar (Tarantula) top 3 linhas:** distribution.BinomialDistribution.111 (1,00); distribution.SaddlePointExpansion.182 (1,00); distribution.BinomialDistribution.102 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 42643 (empatadas no mesmo score: 2)

### MATH-1141_2f2a2dda

- **Maven:** BUILD SUCCESS | Tests run: 6076, Failures: 1, Errors: 1, Skipped: 37 | repo: Tests run: 6076, Failures: 0, Errors: 1, Skipped: 37
- **Testes que falharam no Maven:** distribution.UniformIntegerDistributionTest#testPreconditionUpperBoundInclusive; geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** distribution/UniformIntegerDistribution.java | linhas: 59-66, 68-78
- **Jaguar (Tarantula) top 3 linhas:** distribution.UniformIntegerDistribution.72 (1,00); distribution.UniformIntegerDistribution.74 (1,00); distribution.UniformIntegerDistribution.52 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 42721 (empatadas no mesmo score: 2)

### MATH-1148_4080feff

- **Maven:** BUILD SUCCESS | Tests run: 6081, Failures: 2, Errors: 2, Skipped: 37 | repo: Tests run: 6081, Failures: 1, Errors: 2, Skipped: 37
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.AklToussaintHeuristicTest#testCollinearPointsInAnyOrder; geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; geometry.euclidean.twod.hull.MonotoneChainTest#testCollinearPointsInAnyOrder; ml.neuralnet.sofm.KohonenUpdateActionTest#testUpdate; util.FastMathTest#checkMissingFastMathClasses
- **Patch do desenvolvedor (causa do bug):** geometry/euclidean/twod/hull/ConvexHull2D.java, geometry/euclidean/twod/hull/MonotoneChain.java | linhas: 28-36, 62-74, 80-87, 89-103, 25-31, 80-89
- **Jaguar (Tarantula) top 3 linhas:** geometry.euclidean.twod.hull.ConvexHull2D.97 (1,00); geometry.euclidean.twod.hull.ConvexHull2D.66 (1,00); geometry.euclidean.twod.hull.AbstractConvexHullGenerator2D.103 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 42706 (empatadas no mesmo score: 4)

### MATH-1165_596ccd59

- **Maven:** BUILD SUCCESS | Tests run: 6180, Failures: 1, Errors: 1, Skipped: 37 | repo: Tests run: 6167, Failures: 0, Errors: 1, Skipped: 37
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance
- **Patch do desenvolvedor (causa do bug):** ml/clustering/FuzzyKMeansClusterer.java | linhas: 346-364
- **Jaguar (Tarantula) top 3 linhas:** ml.clustering.FuzzyKMeansClusterer.347 (1,00); ml.clustering.FuzzyKMeansClusterer.348 (1,00); ml.clustering.FuzzyKMeansClusterer.349 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 43004 (empatadas no mesmo score: 60)

### MATH-1203_4aa4c6d3

- **Maven:** BUILD SUCCESS | Tests run: 5864, Failures: 0, Errors: 1, Skipped: 30 | repo: Tests run: 5851, Failures: 1, Errors: 1, Skipped: 30
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.EmpiricalDistributionTest#testNoBinVariance
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/random/EmpiricalDistribution.java | linhas: 799-806
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.distribution.NormalDistribution.142 (1,00); org.apache.commons.math4.random.EmpiricalDistribution.733 (1,00); org.apache.commons.math4.random.EmpiricalDistribution.734 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 9 de 38604 (empatadas no mesmo score: 9)

### MATH-1203_b148046a

- **Maven:** BUILD SUCCESS | Tests run: 5864, Failures: 2, Errors: 0, Skipped: 30 | repo: Tests run: 5851, Failures: 2, Errors: 0, Skipped: 30
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.EmpiricalDistributionTest#testKernelOverrideConstant; org.apache.commons.math4.random.EmpiricalDistributionTest#testNoBinVariance
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/random/EmpiricalDistribution.java | linhas: 593-600, 606-616
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.random.EmpiricalDistribution.614 (1,00); org.apache.commons.math4.random.EmpiricalDistribution.611 (1,00); org.apache.commons.math4.random.EmpiricalDistribution.612 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 38603 (empatadas no mesmo score: 14)

### MATH-1204_a56d4998

- **Maven:** BUILD SUCCESS | Tests run: 6198, Failures: 0, Errors: 1, Skipped: 38 | repo: Tests run: 6185, Failures: 0, Errors: 1, Skipped: 38
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.analysis.solvers.UnivariateSolverUtilsTest#testBracketLoopConditionForB
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/analysis/solvers/UnivariateSolverUtils.java | linhas: 314-321
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.analysis.solvers.UnivariateSolverUtils.353 (1,00); org.apache.commons.math4.analysis.solvers.UnivariateSolverUtils.318 (1,00); org.apache.commons.math4.analysis.solvers.UnivariateSolverUtils.325 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 2 de 43171 (empatadas no mesmo score: 2)

### MATH-1208_ce2badf0

- **Maven:** BUILD SUCCESS | Tests run: 5864, Failures: 2, Errors: 0, Skipped: 30 | repo: Tests run: 5851, Failures: 2, Errors: 0, Skipped: 30
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.EmpiricalDistributionTest#testKernelOverrideConstant; org.apache.commons.math4.random.EmpiricalDistributionTest#testNoBinVariance
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/random/EmpiricalDistribution.java | linhas: 610-617
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.random.EmpiricalDistribution.613 (1,00); org.apache.commons.math4.random.EmpiricalDistribution.609 (1,00); org.apache.commons.math4.random.EmpiricalDistribution.610 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 38608 (empatadas no mesmo score: 1)

### MATH-1211_a06a1584

- **Maven:** BUILD SUCCESS | Tests run: 5865, Failures: 1, Errors: 0, Skipped: 30 | repo: Tests run: 5852, Failures: 1, Errors: 0, Skipped: 30
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.geometry.euclidean.threed.PolyhedronsSetTest#testIssue1211
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/geometry/euclidean/threed/PolyhedronsSet.java | linhas: 240-249, 252-261, 266-277, 298-305
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.geometry.euclidean.threed.PolyhedronsSet.273 (1,00); org.apache.commons.math4.geometry.euclidean.threed.PolyhedronsSet.276 (1,00); org.apache.commons.math4.geometry.euclidean.threed.PolyhedronsSet.278 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 38605 (empatadas no mesmo score: 31)

### MATH-1226_c44bfe00

- **Maven:** BUILD SUCCESS | Tests run: 5821, Failures: 0, Errors: 1, Skipped: 31 | repo: Tests run: 5808, Failures: 0, Errors: 1, Skipped: 31
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.ode.events.EventStateTest#testEventsCloserThanThreshold
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/ode/events/EventState.java | linhas: 296-303
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.ode.nonstiff.LutherIntegrator.67 (1,00); org.apache.commons.math4.ode.nonstiff.LutherIntegrator.59 (1,00); org.apache.commons.math4.ode.nonstiff.LutherIntegrator.62 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 6 de 38163 (empatadas no mesmo score: 10)

### MATH-1230_96eb80ef

- **Maven:** BUILD SUCCESS | Tests run: 5821, Failures: 1, Errors: 0, Skipped: 31 | repo: Tests run: 5808, Failures: 1, Errors: 0, Skipped: 31
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.optim.linear.SimplexSolverTest#testDimensionMatch
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/optim/linear/SimplexSolver.java, src/main/java/org/apache/commons/math4/optim/linear/SimplexTableau.java | linhas: 19-25, 146-152, 28-34, 112-118, 129-142, 154-160
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.optim.linear.Relationship$1.55 (1,00); org.apache.commons.math4.optim.linear.SimplexSolver.228 (1,00); org.apache.commons.math4.optim.linear.SimplexSolver.229 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 267 de 38163 (empatadas no mesmo score: 312)

### MATH-1232_8f35fcb8

- **Maven:** BUILD SUCCESS | Tests run: 5822, Failures: 1, Errors: 0, Skipped: 31 | repo: Tests run: 5809, Failures: 1, Errors: 0, Skipped: 31
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.ode.JacobianMatricesTest#testWrongParameterName
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/ode/UnknownParameterException.java | linhas: 38-45
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.ode.UnknownParameterException.42 (1,00); org.apache.commons.math4.ode.UnknownParameterException.43 (1,00); org.apache.commons.math4.ode.UnknownParameterException.41 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 38172 (empatadas no mesmo score: 5)

### MATH-1241_471e6b07

- **Maven:** BUILD SUCCESS | Tests run: 5826, Failures: 0, Errors: 2, Skipped: 31 | repo: Tests run: 5813, Failures: 0, Errors: 2, Skipped: 31
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.special.GammaTest#testDigammaNonRealArgs; org.apache.commons.math4.special.GammaTest#testTrigammaNonRealArgs
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/special/Gamma.java | linhas: 442-448, 472-478
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.special.Gamma.475 (1,00); org.apache.commons.math4.special.Gamma.445 (1,00); org.apache.commons.math4.analysis.solvers.BaseSecantSolver.85 (0,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 38170 (empatadas no mesmo score: 1)

### MATH-1252_09fe956a

- **Maven:** BUILD SUCCESS | Tests run: 5834, Failures: 1, Errors: 0, Skipped: 31 | repo: Tests run: 5821, Failures: 1, Errors: 0, Skipped: 31
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.util.ResizableDoubleArrayTest#testConstructors
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/util/ResizableDoubleArray.java | linhas: 287-294
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.util.ResizableDoubleArray.428 (1,00); org.apache.commons.math4.util.ResizableDoubleArray.425 (1,00); org.apache.commons.math4.util.ResizableDoubleArray.426 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 36 de 38369 (empatadas no mesmo score: 38)

### MATH-1256_41f29780

- **Maven:** BUILD SUCCESS | Tests run: 5835, Failures: 1, Errors: 0, Skipped: 31 | repo: Tests run: 5822, Failures: 1, Errors: 0, Skipped: 31
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.geometry.euclidean.oned.IntervalTest#testStrictOrdering
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/geometry/euclidean/oned/Interval.java | linhas: 17-23, 36-42
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.geometry.euclidean.oned.Interval.41 (1,00); org.apache.commons.math4.geometry.euclidean.oned.Interval.38 (1,00); org.apache.commons.math4.geometry.euclidean.oned.Interval.40 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 38369 (empatadas no mesmo score: 4)

### MATH-1257_03178c8b

- **Maven:** BUILD SUCCESS | Tests run: 5836, Failures: 1, Errors: 0, Skipped: 31 | repo: Tests run: 5823, Failures: 1, Errors: 0, Skipped: 31
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.distribution.NormalDistributionTest#testCumulativeProbability
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/distribution/NormalDistribution.java | linhas: 193-200
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.distribution.NormalDistribution.196 (1,00); org.apache.commons.math4.distribution.NormalDistribution.193 (1,00); org.apache.commons.math4.distribution.NormalDistribution.192 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 38375 (empatadas no mesmo score: 3)

### MATH-1261_4c4b3e2e

- **Maven:** BUILD SUCCESS | Tests run: 5839, Failures: 1, Errors: 0, Skipped: 31 | repo: Tests run: 5826, Failures: 1, Errors: 0, Skipped: 31
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.fraction.FractionTest#testMath1261
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/fraction/Fraction.java | linhas: 566-573, 597-604
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.fraction.Fraction.569 (1,00); org.apache.commons.math4.fraction.Fraction.281 (1,00); org.apache.commons.math4.fraction.Fraction.280 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 38384 (empatadas no mesmo score: 1)

### MATH-1269_a94ff90a

- **Maven:** BUILD SUCCESS | Tests run: 5879, Failures: 1, Errors: 0, Skipped: 31 | repo: Tests run: 5866, Failures: 1, Errors: 0, Skipped: 31
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.util.FastMathTest#testMath1269
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/util/FastMath.java | linhas: 968-974
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.random.MersenneTwister.132 (1,00); org.apache.commons.math4.random.MersenneTwister.133 (1,00); org.apache.commons.math4.random.MersenneTwister.130 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 223 de 38470 (empatadas no mesmo score: 231)

### MATH-1272_26e878ab

- **Maven:** BUILD SUCCESS | Tests run: 5860, Failures: 0, Errors: 1, Skipped: 31 | repo: Tests run: 5847, Failures: 0, Errors: 1, Skipped: 31
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.util.FastMathTest#testIntPowLongMinValue
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/util/FastMath.java | linhas: 1711-1718, 1723-1730
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.random.MersenneTwister.132 (1,00); org.apache.commons.math4.random.MersenneTwister.133 (1,00); org.apache.commons.math4.random.MersenneTwister.130 (1,00)
- **Jaguar x patch:** nenhuma linha do patch ranqueada

### MATH-1277_fb007815

- **Maven:** BUILD SUCCESS | Tests run: 5872, Failures: 1, Errors: 0, Skipped: 31 | repo: Tests run: 5859, Failures: 1, Errors: 0, Skipped: 31
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.stat.correlation.KendallsCorrelationTest#testMath1277
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/stat/correlation/KendallsCorrelation.java | linhas: 201-208
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.stat.correlation.KendallsCorrelation.222 (1,00); org.apache.commons.math4.stat.correlation.KendallsCorrelation.224 (1,00); org.apache.commons.math4.stat.correlation.KendallsCorrelation.223 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 37 de 38448 (empatadas no mesmo score: 37)

### MATH-1283_9e0c5ad4

- **Maven:** BUILD SUCCESS | Tests run: 5877, Failures: 1, Errors: 0, Skipped: 31 | repo: Tests run: 5864, Failures: 1, Errors: 0, Skipped: 31
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.special.GammaTest#testGammaNegativeDouble
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/special/Gamma.java | linhas: 695-702
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.special.Gamma.712 (1,00); org.apache.commons.math4.special.Gamma.713 (1,00); org.apache.commons.math4.special.Gamma.700 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 3 de 38468 (empatadas no mesmo score: 9)

### MATH-1297_56434517

- **Maven:** BUILD SUCCESS | Tests run: 6018, Failures: 2, Errors: 1, Skipped: 43 | repo: Tests run: 6005, Failures: 2, Errors: 1, Skipped: 43
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.exception.util.LocalizedFormatsTest#testAllPropertiesCorrespondToKeys; org.apache.commons.math4.exception.util.LocalizedFormatsTest#testMessageNumber; org.apache.commons.math4.ode.nonstiff.AdamsBashforthIntegratorTest#testStartFailure
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/exception/util/LocalizedFormats.java, src/main/java/org/apache/commons/math4/ode/MultistepIntegrator.java | linhas: 162-168, 18-24, 248-254
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.ode.MultistepIntegrator.257 (1,00); org.apache.commons.math4.ode.MultistepIntegrator.232 (1,00); org.apache.commons.math4.ode.MultistepIntegrator.194 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 9675 de 38851 (empatadas no mesmo score: 38851)

### MATH-1300_1d635088

- **Maven:** BUILD SUCCESS | Tests run: 5920, Failures: 10, Errors: 0, Skipped: 42 | repo: Tests run: 5907, Failures: 10, Errors: 0, Skipped: 42
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.AbstractRandomGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.BitsStreamGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.ISAACTest#testNextBytesChunks; org.apache.commons.math4.random.MersenneTwisterTest#testNextBytesChunks; org.apache.commons.math4.random.Well1024aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937cTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497aTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497bTest#testNextBytesChunks; org.apache.commons.math4.random.Well512aTest#testNextBytesChunks
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math4/random/AbstractRandomGenerator.java, src/main/java/org/apache/commons/math4/random/BitsStreamGenerator.java | linhas: 109-125, 82-92
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.random.AbstractRandomGenerator.118 (1,00); org.apache.commons.math4.random.AbstractRandomGenerator.117 (1,00); org.apache.commons.math4.random.AbstractRandomGenerator.111 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 38580 (empatadas no mesmo score: 10)

### MATH-286_dbdff075

- **Maven:** BUILD SUCCESS | n/a | repo: Tests run: 2040, Failures: 1, Errors: 0, Skipped: 0
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.AbstractRandomGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.BitsStreamGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.ISAACTest#testNextBytesChunks; org.apache.commons.math4.random.MersenneTwisterTest#testNextBytesChunks; org.apache.commons.math4.random.Well1024aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937cTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497aTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497bTest#testNextBytesChunks; org.apache.commons.math4.random.Well512aTest#testNextBytesChunks
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math/optimization/linear/SimplexTableau.java | linhas: 270-278, 318-342, 430-436
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.random.AbstractRandomGenerator.118 (1,00); org.apache.commons.math4.random.AbstractRandomGenerator.117 (1,00); org.apache.commons.math4.random.AbstractRandomGenerator.111 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 24 de 57196 (empatadas no mesmo score: 26)

### MATH-288_38983e82

- **Maven:** BUILD SUCCESS | n/a | repo: Tests run: 2041, Failures: 1, Errors: 0, Skipped: 0
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.AbstractRandomGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.BitsStreamGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.ISAACTest#testNextBytesChunks; org.apache.commons.math4.random.MersenneTwisterTest#testNextBytesChunks; org.apache.commons.math4.random.Well1024aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937cTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497aTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497bTest#testNextBytesChunks; org.apache.commons.math4.random.Well512aTest#testNextBytesChunks
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math/optimization/linear/SimplexSolver.java | linhas: 77-86
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math4.random.AbstractRandomGenerator.112 (1,00); org.apache.commons.math4.random.AbstractRandomGenerator.111 (1,00); org.apache.commons.math4.random.AbstractRandomGenerator.118 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 472 de 57199 (empatadas no mesmo score: 484)

### MATH-290_b01fcc31

- **Maven:** BUILD SUCCESS | n/a | repo: Tests run: 2042, Failures: 0, Errors: 1, Skipped: 0
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.AbstractRandomGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.BitsStreamGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.ISAACTest#testNextBytesChunks; org.apache.commons.math4.random.MersenneTwisterTest#testNextBytesChunks; org.apache.commons.math4.random.Well1024aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937cTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497aTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497bTest#testNextBytesChunks; org.apache.commons.math4.random.Well512aTest#testNextBytesChunks
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math/optimization/linear/SimplexTableau.java | linhas: 69-76, 103-110, 123-130, 192-201
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math.optimization.linear.SimplexTableau.212 (1,00); org.apache.commons.math.optimization.linear.SimplexTableau.214 (1,00); org.apache.commons.math.optimization.linear.SimplexTableau.213 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 445 de 57205 (empatadas no mesmo score: 517)

### MATH-293_59a0da9c

- **Maven:** BUILD SUCCESS | n/a | repo: Tests run: 2068, Failures: 0, Errors: 1, Skipped: 0
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.AbstractRandomGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.BitsStreamGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.ISAACTest#testNextBytesChunks; org.apache.commons.math4.random.MersenneTwisterTest#testNextBytesChunks; org.apache.commons.math4.random.Well1024aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937cTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497aTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497bTest#testNextBytesChunks; org.apache.commons.math4.random.Well512aTest#testNextBytesChunks
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math/optimization/linear/SimplexTableau.java | linhas: 74-80, 113-119, 301-307, 332-344, 349-356, 443-458, 471-478, 562-566
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math.linear.Array2DRowRealMatrix.356 (1,00); org.apache.commons.math.linear.Array2DRowRealMatrix.355 (1,00); org.apache.commons.math.linear.Array2DRowRealMatrix.358 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 37 de 57280 (empatadas no mesmo score: 49)

### MATH-294_2c8a114f

- **Maven:** BUILD SUCCESS | n/a | repo: Tests run: 2081, Failures: 0, Errors: 3, Skipped: 0
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.AbstractRandomGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.BitsStreamGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.ISAACTest#testNextBytesChunks; org.apache.commons.math4.random.MersenneTwisterTest#testNextBytesChunks; org.apache.commons.math4.random.Well1024aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937cTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497aTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497bTest#testNextBytesChunks; org.apache.commons.math4.random.Well512aTest#testNextBytesChunks
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math/random/RandomDataImpl.java | linhas: 322-352, 356-363, 374-442
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math.random.RandomDataImpl.398 (1,00); org.apache.commons.math.random.RandomDataImpl.400 (1,00); org.apache.commons.math.random.RandomDataImpl.401 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 57415 (empatadas no mesmo score: 50)

### MATH-305_ef9b639a

- **Maven:** BUILD SUCCESS | n/a | repo: Tests run: 2091, Failures: 0, Errors: 1, Skipped: 0
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.AbstractRandomGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.BitsStreamGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.ISAACTest#testNextBytesChunks; org.apache.commons.math4.random.MersenneTwisterTest#testNextBytesChunks; org.apache.commons.math4.random.Well1024aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937cTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497aTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497bTest#testNextBytesChunks; org.apache.commons.math4.random.Well512aTest#testNextBytesChunks
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math/util/MathUtils.java | linhas: 1621-1630
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math.stat.clustering.KMeansPlusPlusClusterer.156 (1,00); org.apache.commons.math.stat.clustering.KMeansPlusPlusClusterer.155 (1,00); org.apache.commons.math.stat.clustering.KMeansPlusPlusClusterer.162 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 50 de 57614 (empatadas no mesmo score: 56)

### MATH-309_0596e314

- **Maven:** BUILD SUCCESS | n/a | repo: Tests run: 2085, Failures: 3, Errors: 0, Skipped: 0
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.AbstractRandomGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.BitsStreamGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.ISAACTest#testNextBytesChunks; org.apache.commons.math4.random.MersenneTwisterTest#testNextBytesChunks; org.apache.commons.math4.random.Well1024aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937cTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497aTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497bTest#testNextBytesChunks; org.apache.commons.math4.random.Well512aTest#testNextBytesChunks
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math/random/RandomDataImpl.java | linhas: 457-469
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math.random.RandomDataImpl.466 (1,00); org.apache.commons.math.random.RandomDataImpl.467 (1,00); org.apache.commons.math.random.RandomDataImpl.470 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 57572 (empatadas no mesmo score: 2)

### MATH-318_83f18d52

- **Maven:** BUILD SUCCESS | n/a | repo: Tests run: 2087, Failures: 1, Errors: 0, Skipped: 0
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.AbstractRandomGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.BitsStreamGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.ISAACTest#testNextBytesChunks; org.apache.commons.math4.random.MersenneTwisterTest#testNextBytesChunks; org.apache.commons.math4.random.Well1024aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937cTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497aTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497bTest#testNextBytesChunks; org.apache.commons.math4.random.Well512aTest#testNextBytesChunks
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math/linear/EigenDecompositionImpl.java | linhas: 1132-1139
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math.linear.EigenDecompositionImpl.1140 (1,00); org.apache.commons.math.linear.EigenDecompositionImpl.1138 (1,00); org.apache.commons.math.linear.EigenDecompositionImpl.1144 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 2 de 57611 (empatadas no mesmo score: 35)

### MATH-320_b2f3f6db

- **Maven:** BUILD SUCCESS | n/a | repo: Tests run: 2125, Failures: 2, Errors: 0, Skipped: 0
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.AbstractRandomGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.BitsStreamGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.ISAACTest#testNextBytesChunks; org.apache.commons.math4.random.MersenneTwisterTest#testNextBytesChunks; org.apache.commons.math4.random.Well1024aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937cTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497aTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497bTest#testNextBytesChunks; org.apache.commons.math4.random.Well512aTest#testNextBytesChunks
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math/linear/SingularValueDecompositionImpl.java | linhas: 159-186, 247-273
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math.linear.SingularValueDecompositionImpl.143 (1,00); org.apache.commons.math.linear.SingularValueDecompositionImpl.293 (1,00); org.apache.commons.math.linear.SingularValueDecompositionImpl.288 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 30 de 57746 (empatadas no mesmo score: 31)

### MATH-320_c06cc933

- **Maven:** BUILD SUCCESS | n/a | repo: Tests run: 2124, Failures: 2, Errors: 1, Skipped: 0
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.AbstractRandomGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.BitsStreamGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.ISAACTest#testNextBytesChunks; org.apache.commons.math4.random.MersenneTwisterTest#testNextBytesChunks; org.apache.commons.math4.random.Well1024aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937cTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497aTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497bTest#testNextBytesChunks; org.apache.commons.math4.random.Well512aTest#testNextBytesChunks
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math/linear/SingularValueDecomposition.java, src/main/java/org/apache/commons/math/linear/SingularValueDecompositionImpl.java | linhas: 24-33, 21-33, 76-88, 113-123, 127-164, 205-242, 262-270, 273-287, 317-337, 344-354, 356-383, 385-412, 414-445, 451-468
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math.linear.EigenDecompositionImpl.1846 (1,00); org.apache.commons.math.linear.EigenDecompositionImpl.1849 (1,00); org.apache.commons.math.linear.EigenDecompositionImpl.1860 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 52 de 57758 (empatadas no mesmo score: 66)

### MATH-326_ce185345

- **Maven:** BUILD SUCCESS | n/a | repo: Tests run: 2119, Failures: 2, Errors: 0, Skipped: 0
- **Testes que falharam no Maven:** geometry.euclidean.twod.hull.GrahamScan2DTest#testBug; ml.clustering.FuzzyKMeansClustererTest#testSingleCluster; random.CorrelatedRandomVectorGeneratorTest#testSampleWithZeroCovariance; org.apache.commons.math4.random.AbstractRandomGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.BitsStreamGeneratorTest#testNextBytesChunks; org.apache.commons.math4.random.ISAACTest#testNextBytesChunks; org.apache.commons.math4.random.MersenneTwisterTest#testNextBytesChunks; org.apache.commons.math4.random.Well1024aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937aTest#testNextBytesChunks; org.apache.commons.math4.random.Well19937cTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497aTest#testNextBytesChunks; org.apache.commons.math4.random.Well44497bTest#testNextBytesChunks; org.apache.commons.math4.random.Well512aTest#testNextBytesChunks
- **Patch do desenvolvedor (causa do bug):** src/main/java/org/apache/commons/math/linear/AbstractRealVector.java, src/main/java/org/apache/commons/math/linear/ArrayRealVector.java, src/main/java/org/apache/commons/math/linear/OpenMapRealVector.java | linhas: 206-212, 694-700, 703-709, 712-722, 495-512, 557-585
- **Jaguar (Tarantula) top 3 linhas:** org.apache.commons.math.linear.OpenMapRealVector.562 (1,00); org.apache.commons.math.linear.OpenMapRealVector.565 (1,00); org.apache.commons.math.linear.OpenMapRealVector.564 (1,00)
- **Jaguar x patch:** 1a linha do patch na posicao 1 de 57429 (empatadas no mesmo score: 26)

