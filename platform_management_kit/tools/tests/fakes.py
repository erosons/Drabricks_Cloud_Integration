"""Fake SDK clients for offline tests and the demo build."""
from types import SimpleNamespace as NS


def E(v):  # enum-like
    return NS(value=v)


class FakeWorkspace:
    """Minimal stand-in for databricks.sdk.WorkspaceClient."""

    def __init__(self):
        self.clusters = NS(list=lambda: [
            NS(cluster_id="0101-abc", cluster_name="shared-eng", cluster_source=E("UI"), policy_id="P1",
               custom_tags={"cost_center": "CC100"}, creator_user_name="a@x.com"),
            NS(cluster_id="job-1", cluster_name="job-cluster", cluster_source=E("JOB"), policy_id=None,
               custom_tags={}, creator_user_name="sp")])
        self.cluster_policies = NS(list=lambda: [NS(policy_id="P1", name="cp-prd-engineer-jobs")])
        self.warehouses = NS(list=lambda: [NS(id="wh1", name="wh-energy-prd-bi", creator_name="a@x.com",
                                              tags=NS(custom_tags=[NS(key="domain", value="energy")]))])
        self.instance_pools = NS(list=lambda: [])
        self.jobs = NS(list=lambda expand_tasks=False: [
            NS(job_id=11, creator_user_name="a@x.com",
               settings=NS(name="job-energy-etrm-prd-ingest", tags={"owner_group": "grp-trading"},
                           run_as=NS(service_principal_name="app-123", user_name=None), deployment=NS(kind="BUNDLE")))])
        self.pipelines = NS(list_pipelines=lambda: [NS(pipeline_id="pl1", name="Silver Trades",
                                                       run_as_user_name="sp", creator_user_name="a")])
        self.serving_endpoints = NS(list=lambda: [])
        self.apps = NS(list=lambda: (_ for _ in ()).throw(PermissionError("apps not enabled")))
        self.secrets = NS(list_scopes=lambda: [NS(name="kv-scope")])
        self.token_management = NS(list=lambda: [])
        self.metastores = NS(current=lambda: NS(metastore_id="ms-1"))
        self.storage_credentials = NS(list=lambda: [NS(name="sc_energy_prd_managed", owner="grp-admin",
                                                       azure_managed_identity=NS(access_connector_id="/SUBS/x/AC"))])
        self.external_locations = NS(list=lambda: [NS(name="el_energy_prd_landing", owner="grp-admin",
                                                      credential_name="sc_energy_prd_managed")])
        self.catalogs = NS(list=lambda: [NS(name="energy_prd", owner="grp-energy", metastore_id="ms-1",
                                            properties={"environment": "prd"}),
                                         NS(name="system", owner="", metastore_id="ms-1", properties={})])
        self.schemas = NS(list=lambda catalog_name: [NS(name="silver_trading", full_name=f"{catalog_name}.silver_trading",
                                                        owner="grp-energy"),
                                                     NS(name="information_schema", full_name="x", owner="")])
        self.volumes = NS(list=lambda catalog_name, schema_name: [])
        self.connections = NS(list=lambda: [])

    def get_workspace_id(self):
        return 555
