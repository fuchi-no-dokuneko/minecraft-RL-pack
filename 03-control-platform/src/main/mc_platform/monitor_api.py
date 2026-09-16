import asyncio
from .resources import ResourceMonitor
from .training_metrics import MetricSample,TrainingMetrics


def install(app,registry,manager):
    metrics=TrainingMetrics()
    monitor=ResourceMonitor(manager) if manager else None
    guard=asyncio.Lock()

    @app.get('/api/resources')
    async def resources():
        if monitor is None:return dict(code='FEATURE_DISABLED')
        async with guard:
            return await asyncio.to_thread(monitor.read,registry.listing())

    @app.post('/api/training/metrics')
    async def publish(sample:MetricSample):
        return dict(code='OK',sample=metrics.publish(sample,registry))

    @app.get('/api/training')
    async def training():
        return dict(jobs=metrics.listing())
