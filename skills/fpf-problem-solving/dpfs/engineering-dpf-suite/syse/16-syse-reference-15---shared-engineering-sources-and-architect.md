## SYSE.Reference:15 - Shared engineering sources and architectural choices


When adapting a Method from another field, recover the question it helped answer there. Which part of the reasoning still applies to this System and which result depends on the local equipment, people, services or conditions of use? Check the proposed arrangement in the receiving practice. The sources below illustrate how to make this choice.

[ISO/IEC/IEEE 15288:2023](https://www.iso.org/standard/81702.html) supplies process scope that includes acquisition
and supply within or outside an organization. The historical
[NASA Systems Engineering Handbook, Rev 2 (2016)](https://www.nasa.gov/wp-content/uploads/2018/09/nasa_systems_engineering_handbook_0.pdf)
distinguishes realization through purchase, making, coding and reuse, together with enabling products,
integration and verification. The synthesis retains those connected questions and selects the next Method according to the result needed.
`SYSE.24`'s
[source comparison](32-syse-24---choose-how-the-project-will-obtain-a-needed-engine.md#syse2411---sota-echoing) explains why the
complete obtaining arrangement is compared, including internal work, provider contributions and continuing
burden. For an actual choice, compare the available suppliers and ways of doing the work locally. Check the applicable contract and identify the agent authorized to release the result.

`SYSE.12`'s [source comparison](35-syse-12---develop-or-retain-an-engineering-platform-for-prac.md#syse1211---sota-and-source-use) relates task-oriented software-platform
practice and qualified software-work evidence to manufacturing arrangements with different participants,
physical means and information-use conditions. Carry over the inquiry into what the practitioner needs to accomplish. Establish separately which professional operations can supply that result here and how to qualify them.

DORA and CNCF's platform lines, detailed below, provide a direct task-and-product treatment of internal
software provision, including composition over existing capability providers. `SYSE.12` adopts that answer
where it fits and compares it with retaining competent local provision. For mixed physical and software Work,
its synthesis adds the capability, provider and evidence checks the engineering decision calls for. Include the work of keeping those checks useful. For example, in the pump case in `SYSE.12:5` the team spent six person-hours on manual evidence assembly and two and a half with the revised platform. The platform team agreed to maintain the links for the campaign. The support provider arranged for recovery on the planned shifts. To estimate total savings, find out how often the assembly saving is likely to recur and compare it with any extra work of maintenance and recovery over the same period.

The software profile connects build, environment, data, deployment and observation Methods with source procedures where applicable. For example, SLSA's procedure addresses consumer verification under a configured trust basis. To judge application correctness, use evidence about application behaviour. To establish deployment, check what was installed and observed at runtime. For the release decision, identify what the authorized agent approved for use. The source table indicates which of these contributions each source supports.

The historical SRE sources supply operating distinctions within the conditions described here. For example, implementation documentation can identify a trial whose observations leave the exposure decision open, or specify how far back an alert can look. Compare that information with the assumptions of the earlier recommendation. Reconsider the affected choice when a better supported Method changes what to do or another application exposes a limit to the transfer.
