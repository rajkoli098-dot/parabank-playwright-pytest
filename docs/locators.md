# ParaBank Locators

Parabank Page Locators choose and why I choose.

## 1. All Locators

| Elements        | Locator                                                                        | Why?                                                                                                |
|-----------------|--------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------|
| Login Fields    | Username=//input[@name='username']<br/>Password=//input[@name='password']<br/> | XPATH its better when no role specific element is present.                                          |
| Button          | Login Button=get_by_role("button", name="Log In")<br/>                         | get_by_role is best when role is mentioned.                                                         |
| Error           | get_by_role("heading", name="Error!")                                          | get_by_role when Error visibility needed                                                            |
| Welcome Message | XPATH=//p[@class='smallText']/b                                                                         | XPATH is better when any text field is needed for assertion.                                        |
| Links           |    get_by_role("link", name="Register")                                                                            | Links are user can see it on UI, so better used get_by_role as link for better user experince test. |
|                 |                                                                                |                                                                                                     |
|                 |                                                                                |                                                                                                     |
|                 |                                                                                |                                                                                                     |
|                 |                                                                                |                                                                                                     |
|                 |                                                                                |                                                                                                     |
|                 |                                                                                |                                                                                                     |
|                 |                                                                                |                                                                                                     |
|                 |                                                                                |                                                                                                     |
