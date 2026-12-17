=begin

# REQ-03-05-04-View_All_Product_Offering_Qualifications

Requirements for the endpoint described in TOD-03-05-04-View_All_Product_Offering_Qualifications.

=end

| Req. ID                        | Description                         | Comment / Understanding                  | Related Candidate Requirements | Category                       |
| ------------------------------ | ----------------------------------- | ---------------------------------------- | ------------------------------ | ------------------------------ |
| __PSI-03-05-04-01__ | The interface shall allow a customer to retrieve all qualifications they created in a PSS. | Parameters: *offset*, *limit*; the list is returned in parts (PSI-ICD, High-Level Connection). | - | QUALIFICATION |
| __PSI-03-05-04-02__ | The interface shall allow a customer to filter the qualifications they created at least by their state. | Property: *state*. | - | QUALIFICATION |
| __PSI-03-05-04-03__ | The interface shall allow a customer to control read access to the qualifications they have created in the PSS. | PSI-ICD, Authorization and Data Visibility. | - | QUALIFICATION, SEC |

Table: Requirements for viewing all product offering qualifications. {#tbl:table-PSI-REQ-03-05-04}
