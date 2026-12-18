import unittest
from pathlib import Path
import pandas as pd
from run import prepare


class Pipeline(unittest.TestCase):
    def test_time_boundary(self):
        for name in ('dispatch', 'fares', 'demand'):
            train, test, features, _ = prepare(name)
            self.assertLess(train.get('end', train.time).max(), test.time.min())
            self.assertFalse(set(features) & {'actual', 'minutes', 'fare', 'registered', 'casual', 'count'})
            self.assertFalse(test[features].isna().any().any())

    def test_reconcile(self):
        for row in pd.read_csv('scores.csv').itertuples():
            audit = pd.read_csv(Path(row.project) / 'audit.csv')
            self.assertEqual(audit.observations.sum(), row.holdout)
            self.assertAlmostEqual((audit.mae*audit.observations).sum()/row.holdout,
                                   row.model, delta=.006)

    def test_queue(self):
        for file in Path('.').glob('*/review.csv'):
            q = pd.read_csv(file)
            self.assertEqual(len(q), 12)
            self.assertTrue(q.decision.eq('pending').all())
            self.assertLess((q.actual-q.model-q.gap).abs().max(), .011)
            key = {'dispatch': q.gap, 'fares': q.gap.abs(), 'demand': q.model}
            self.assertTrue(key[file.parent.name].is_monotonic_decreasing)


if __name__ == '__main__':
    unittest.main()
